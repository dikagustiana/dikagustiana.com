import { readFileSync, realpathSync } from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';

const manifestHash = '3ae676df6f99d4412a7517cfad2efa05885e53b6c7762db6c4f5735a9ce7bb52';
const groups: Record<string, string> = {
  'nickel-downstream': 'B',
  'nickel-to-stainless': 'D',
  'nickel-to-mhp': 'E',
  'nickel-integrated': 'F',
};
type ReleaseEntry = {
  file: string;
  group_id: string;
  structure: string;
  status: string;
  sha256: string;
  bytes: number;
};
type Shortfall = { company: string; first_month: string; months: number };

const years = Array.from({ length: 9 }, (_, i) => 2027 + i);
const scenarios = ['Base', 'Bear', 'Bull'];
const metrics = ['pendapatan', 'ebitda', 'laba_bersih', 'kas', 'pinjaman', 'ekuitas'];
type Series = Record<string, number | null>;
type Statement = Record<string, Series>;
type Summary = {
  kode: string;
  satuan: string;
  status: string;
  tahun: number[];
  skenario: Record<string, Statement>;
  laba_rugi: Statement;
  neraca: Statement;
  arus_kas: Statement;
};

function check(ok: unknown): asserts ok {
  if (!ok)
    throw new Error('Invalid local Industry release. Check version, integrity, units and periods.');
}

const annual = (rows: Statement, keys = Object.keys(rows)) => {
  check(keys.length > 0);
  return Object.fromEntries(
    keys.map((key) => [
      key,
      years.map((y) => {
        const value = rows[key]?.[y];
        check(value === null || Number.isFinite(value));
        return value;
      }),
    ]),
  );
};

export function standalone(d: Summary, id: string) {
  check(d.kode === id && d.satuan === 'Rp nominal' && d.status === 'USULAN, data REKAAN');
  check(JSON.stringify(d.tahun) === JSON.stringify(years));
  const summary = Object.fromEntries(scenarios.map((s) => [s, annual(d.skenario[s], metrics)]));
  const base = [d.laba_rugi, d.neraca, d.arus_kas].map((rows) => annual(rows));
  return { id, summary, base, years };
}

type Amount = string | null;
type Row = {
  line: string;
  label: string;
  monthly: Amount[];
  quarterly: Amount[];
  values: Record<string, Amount>;
};
type Company = Record<'income_statement' | 'balance_sheet' | 'cash_flow' | 'equity', Row[]> & {
  id: string;
};
type Group = {
  source_commit: string;
  status: string;
  schema_version: string;
  unit: string;
  group: { id: string };
  scenarios: {
    id: string;
    cash_shortfalls: Shortfall[];
    minimum_cash_shortfalls?: Shortfall[];
    checks: { failed: number; warnings: number };
    consolidated: Company;
    companies: Company[];
  }[];
};

// This adapter accepts only the exact local-review release from the supplied manifest.
// Refresh the pin only after validating a new release with the DI-Lab checker.
function integrated(
  d: Group,
  entry: Pick<ReleaseEntry, 'group_id' | 'status'>,
  commit: string,
  selected = scenarios,
) {
  check(d.source_commit === commit && d.schema_version === '1.1' && d.unit === 'IDR million');
  check(d.group.id === entry.group_id && d.status === entry.status);
  const statements = ['income_statement', 'balance_sheet', 'cash_flow', 'equity'] as const;
  const toRows = (company: Company) =>
    statements.map((key) => {
      const rows = company[key];
      check(rows.length && new Set(rows.map((r) => r.line)).size === rows.length);
      return Object.fromEntries(
        rows.map((r) => {
          const intervals = {
            Annual: years.map((y) => r.values[y]),
            Quarterly: r.quarterly,
            Monthly: r.monthly,
          };
          check(r.monthly.length === 108 && r.quarterly.length === 36);
          check(
            Object.values(intervals)
              .flat()
              .every((v) => v === null || (typeof v === 'string' && /^-?\d+(?:\.\d+)?$/.test(v))),
          );
          return [r.line, { label: r.label, ...intervals }];
        }),
      );
    });
  return Object.fromEntries(
    selected.map((name) => {
      const sc = d.scenarios.find((s) => s.id === name.toLowerCase());
      check(sc);
      const companies = Object.fromEntries(sc.companies.map((c) => [c.id, toRows(c)]));
      check(!companies.charter && (groups[d.group.id] !== 'F' || companies.barging));
      return [
        name,
        {
          reports: { consolidated: toRows(sc.consolidated), ...companies },
          checks: sc.checks,
          negative: sc.cash_shortfalls,
          below: sc.minimum_cash_shortfalls ?? [],
        },
      ];
    }),
  );
}

export function dataAssets(dir: string, expected: string, groupPath?: string) {
  const files = new Map<string, string>();
  function read(name: string, hash: string) {
    const file = realpathSync(path.join(dir, name));
    check(path.dirname(file) === dir);
    const raw = readFileSync(file);
    check(createHash('sha256').update(raw).digest('hex') === hash);
    return JSON.parse(raw.toString());
  }
  const registry: {
    commit: string;
    entries: Record<string, { name: string; status: string; hash: string }>;
  } = read('registry.json', expected);
  check(/^[a-f0-9]{40}$/.test(registry.commit) && Object.keys(registry.entries).length === 80);
  for (const [id, item] of Object.entries(registry.entries)) {
    check(/^(OPS|PRD)-\d{2}$/.test(id) && ['LOLOS', 'LOLOS RAPUH', 'GAGAL'].includes(item.status));
    const model = standalone(read(id + '.json', item.hash), id);
    files.set('industry-data/' + item.hash + '.json', JSON.stringify(model));
  }
  const packages: Record<string, { hash: string; status: string; commit: string }> = {};
  if (groupPath) {
    const manifest = JSON.parse(readFileSync(groupPath, 'utf8'));
    check(createHash('sha256').update(JSON.stringify(manifest)).digest('hex') === manifestHash);
    check(manifest.channel === 'local-review' && manifest.publication_approved === false);
    const root = realpathSync(path.join(path.dirname(groupPath), 'keluaran'));
    for (const item of manifest.entries as ReleaseEntry[]) {
      check(path.basename(item.file) === item.file);
      const file = realpathSync(path.join(root, item.file));
      check(path.dirname(file) === root);
      const bytes = readFileSync(file);
      check(
        bytes.length === item.bytes && createHash('sha256').update(bytes).digest('hex') === item.sha256,
      );
      const name = groups[item.group_id] + ' ' + item.structure;
      packages[name] = { hash: item.sha256, status: item.status, commit: manifest.source_commit };
      const source = JSON.parse(bytes.toString());
      const report = integrated(source, item, manifest.source_commit);
      files.set(
        'industry-data/' + item.sha256 + '.json',
        JSON.stringify({ name, report, caveats: source.caveats ?? [] }),
      );
    }
  }
  const payload = JSON.stringify({ ...registry, packages });
  const runtime = readFileSync('scripts/industry/reader.js', 'utf8');
  const source = '(' + runtime + ')(' + payload + ');';
  const script = 'reader-' + createHash('sha256').update(source).digest('hex').slice(0, 12) + '.js';
  files.set('industry-data/' + script, source);
  files.set(
    'industry-data/index.html',
    readFileSync('scripts/industry/reader.html', 'utf8').replace('READER_JS', script),
  );
  return { files, source: '(' + runtime + ')(' + payload + ',industryPanel);' };
}

export function calculationResult(
  code: string,
  scenario: string,
  result:
    | Group
    | { annual: Pick<Summary, 'laba_rugi' | 'neraca' | 'arus_kas'>; months: number; first: string },
) {
  if ('annual' in result) {
    const { laba_rugi, neraca, arus_kas } = result.annual;
    const rows = [laba_rugi, neraca, arus_kas].map((s) => annual(s));
    const summary = annual({ ...laba_rugi, ...neraca }, metrics);
    return { rows, summary, months: result.months, first: result.first };
  }
  check(groups[result.group.id] === code.split(' ')[0]);
  const report = integrated(
    result,
    { group_id: result.group.id, status: result.status },
    '54e4c9ebabdefbf0781ea2e9d0895a9481e1bc6c',
    [scenario],
  );
  return { current: report[scenario], status: result.status };
}
