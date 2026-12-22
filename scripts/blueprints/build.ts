/**
 * Industry Blueprints content build: Flowchart Factory drawio → JSON
 * (docs/prd/industry-blueprints/README.md §3).
 *
 *   node --experimental-strip-types scripts/blueprints/build.ts <inputDir> [--out <dir>]
 *   npx tsx scripts/blueprints/build.ts <inputDir> [--out <dir>]
 *   npm run build:blueprints
 *
 * Writes <out>/<code>.json (Blueprint), <out>/index.json (BlueprintIndex) and
 * <out>/_build-report.md. Default out: src/content/blueprints. Files whose
 * name contains BMG or kasus are client-derived: never read, listed as
 * skipped. Deterministic: same input, byte-identical output.
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import type { Blueprint, BlueprintIndex } from '../../src/lib/blueprints/content.ts';
import { CONTENT_SCHEMA, GROUPS } from '../../src/lib/blueprints/content.ts';
import { extractBlueprint, indexEntryOf, skippedReport } from './extract.ts';
import type { FileReport } from './extract.ts';

export { decodePage, parseXml, stripHtml } from './drawio.ts';
export { extractBlueprint } from './extract.ts';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
export const DEFAULT_OUT = path.join(ROOT, 'src/content/blueprints');

/** Client-derived sources: skipped by name, never opened. */
export const CLIENT_DERIVED = /bmg|kasus/i;

const cmpStr = (a: string, b: string) => (a < b ? -1 : a > b ? 1 : 0);
const json = (v: unknown) => `${JSON.stringify(v, null, 2)}\n`;

export interface BuildResult {
  outDir: string;
  /** File names written into outDir, sorted. */
  written: string[];
  blueprints: Blueprint[];
  reports: FileReport[];
  reportMd: string;
}

/** Builds every *.drawio in inputDir into outDir. */
export function buildAll(inputDir: string, outDir: string): BuildResult {
  const files = fs
    .readdirSync(inputDir)
    .filter((f) => /\.drawio$/i.test(f))
    .sort(cmpStr);
  const reports: FileReport[] = [];
  const byCode = new Map<string, Blueprint>();
  for (const f of files) {
    if (CLIENT_DERIVED.test(f)) {
      reports.push(skippedReport(f, 'client-derived (name contains BMG or kasus); not read'));
      continue;
    }
    const { blueprint, report } = extractBlueprint(f, fs.readFileSync(path.join(inputDir, f)));
    if (blueprint && byCode.has(blueprint.code)) {
      reports.push(skippedReport(f, `duplicate code ${blueprint.code}; the first file in name order was built`, blueprint.code));
      continue;
    }
    if (blueprint) byCode.set(blueprint.code, blueprint);
    reports.push(report);
  }
  const blueprints = [...byCode.values()].sort((a, b) => GROUPS.indexOf(a.group) - GROUPS.indexOf(b.group) || cmpStr(a.code, b.code));
  const index: BlueprintIndex = { schema: CONTENT_SCHEMA, origin: 'factory', entries: blueprints.map(indexEntryOf) };
  const reportMd = renderReport(reports, blueprints);

  fs.mkdirSync(outDir, { recursive: true });
  const written: string[] = [];
  for (const bp of blueprints) {
    fs.writeFileSync(path.join(outDir, `${bp.code}.json`), json(bp));
    written.push(`${bp.code}.json`);
  }
  fs.writeFileSync(path.join(outDir, 'index.json'), json(index));
  fs.writeFileSync(path.join(outDir, '_build-report.md'), reportMd);
  written.push('index.json', '_build-report.md');
  return { outDir, written: written.sort(cmpStr), blueprints, reports, reportMd };
}

const HEURISTICS = [
  'Pages by name prefix, case-insensitive: `0 …`/"peta siklus" cycle map; `PR-E<n>`/`OP-E<n>` stage; `P …`/"pasangan tersembunyi" hidden pairs; `K …`/"kontribusi" contribution; `UE …`/"pohon driver" driver tree; `FSLI…` FSLI map. Other pages are listed and not read.',
  'Code: first `PRD-nn`/`OPS-nn` in the file name, cross-checked against codes in page names and labels.',
  'Vertex kinds: rhombus (or flowchart decision shape) → decision; swimlane/pool style → lane; text style or no border and no/white fill → text; else other. Cycle map: label starting `PR-E<n>`/`OP-E<n>`/`E<n>` → stage; first line `^[A-Z0-9]{2,5}$` with a letter → external. Stage pages: label starting `PR-E<n>.<m>`/`OP-E<n>.<m>`/`E<n>.<m>` → step (a diamond with a step ref stays a decision but also counts as a step).',
  'Lanes: swimlane/pool styles, or a non-text box ≥3× as wide as tall holding a step centre. A lane holding another lane is a pool, not a role. Unlabelled band → its label is the left-most text cell inside it, left of its steps. Role = smallest lane holding the step box centre.',
  'Step rows: a cell whose whole label is Dokumen / Data lahir / FSLI / Rumus UE (any case, trailing colon allowed) is a row label; cells overlapping its band vertically belong to that row and go to the step box they overlap most in x. "Dokumen: …"-style lines inside a step box are read too. "—", "-", "–" or empty → null.',
  'Goal: a cell starting `Tujuan:`/`Goal:`/`Sasaran:`. Stage name: page name after the ref, else a title cell starting with the stage ref.',
  'Hidden pairs: a table with A and B header columns if present; otherwise text read row by row (rows by vertical overlap, cells by x), split at each `<CODE>-nn` id: type = after "·" to the first ". ", A: … B: … , loss rule = the sentence from "Rugi". Stage = an E-ref inside the entry, else the last E-ref between the previous entry and this id.',
  'Driver tree: every labelled non-text box (plus text cells an edge touches) is a node. Root = the single node with no incoming edge, else the single node with incoming but no outgoing edges, else the left-most node. Title = first line; formula/unit from the other lines (unit = first `[...]`); `Langkah:` refs split on commas; `FSLI:` text. Other text cells → note.',
  'Name: "Indonesian (English)" in the driver-tree root title, else a UE or cycle-map text cell naming the code, else the file name words with nameEn "".',
  'FSLI: header row with FSLI plus ≥2 of LK / Langkah / Driver-Rumus / Variabel UE; checks header with Cek plus ≥2 of Hitungan / Dilaporkan / Kapan. Rows below a header until another header, a heading spanning columns, a row outside the table or a vertical gap > max(40, 2× row height). Step refs drop the `PR-`/`OP-` prefix.',
  'Contribution: units table = first row of ≥3 short non-numeric cells with a data row under it (unit label = its first header, lower-cased, else the page name after "per"); actions = lines under a "…dikerjakan" heading, else "•" lines; reconciliation = the label/value rows around "Laba operasi"; waterfall = a "waterfall"/"terburuk"/"worst" heading and the label/value rows under it.',
  'Edges: polyline from the source (exitX/Y if set, else its centre clipped to its outline towards the next point; sourcePoint only without a source), waypoints, to the target likewise. Orthogonal/elbow styles are approximated with right-angle bends. Arrow unless endArrow=none; dashed when dashed=1. Label = value, else its edge-label child cells.',
  'Geometry: child cells offset by their containers; empty `group` containers dropped; each page shifted to start at 0,0 and rounded to 2 decimals. Diagram vertices and edges keep the drawio z-order (document order).',
];

function renderReport(reports: FileReport[], blueprints: Blueprint[]): string {
  const built = reports.filter((r) => r.status === 'built').sort((a, b) => cmpStr(a.code ?? '', b.code ?? '') || cmpStr(a.file, b.file));
  const skipped = reports.filter((r) => r.status === 'skipped').sort((a, b) => cmpStr(a.file, b.file));
  const names = new Map(blueprints.map((b) => [b.code, b.nameId]));
  const esc = (s: string) => s.replace(/\|/g, '\\|').replace(/`/g, "'");
  const L: string[] = [];
  L.push('# Industry Blueprints build report', '');
  L.push('Generated by `scripts/blueprints/build.ts` from the Flowchart Factory drawio files. Same input, same report.', '');
  L.push(`Built: ${built.length}. Skipped: ${skipped.length}.`, '');
  L.push('| Code | Name | Stages | Steps | Pairs | Tree nodes | FSLI rows | Checks | Units | Missing pages | Unparsed |');
  L.push('|---|---|---|---|---|---|---|---|---|---|---|');
  for (const r of built) {
    const c = r.counts;
    L.push(
      `| ${r.code} | ${esc(names.get(r.code ?? '') ?? '')} | ${r.stageCount} | ${c.steps} | ${c.hiddenPairs} | ${c.treeNodes} | ${c.fsliRows} | ${c.fsliChecks} | ${c.contributionUnits} | ${r.missingPages.length} | ${r.unparsed.length} |`,
    );
  }
  L.push('');
  for (const r of built) {
    L.push(`## ${r.code} · ${names.get(r.code ?? '') ?? ''}`, '');
    L.push(`- Source: \`${esc(r.file)}\``);
    L.push(`- Stages: ${r.stageCount}`);
    L.push(`- Pages found: ${r.pagesFound.length ? r.pagesFound.map((p) => `\`${esc(p)}\``).join(', ') : 'none'}`);
    L.push(`- Missing pages: ${r.missingPages.length ? r.missingPages.join('; ') : 'none'}`);
    const c = r.counts;
    L.push(`- Counts: ${c.steps} steps, ${c.hiddenPairs} hidden pairs, ${c.treeNodes} driver-tree nodes, ${c.fsliRows} FSLI rows, ${c.fsliChecks} checks, ${c.contributionUnits} contribution units`);
    if (r.notes.length) {
      L.push('- Notes:');
      for (const n of r.notes) L.push(`  - ${n}`);
    }
    if (r.unparsed.length) {
      L.push('- Unparsed cells:');
      for (const u of r.unparsed) L.push(`  - \`${esc(u.page)}\` · \`${esc(u.id)}\` · ${u.text}`);
    } else L.push('- Unparsed cells: none');
    L.push('');
  }
  L.push('## Skipped files', '');
  if (!skipped.length) L.push('None.');
  for (const r of skipped) L.push(`- \`${esc(r.file)}\`: ${r.reason}`);
  L.push('', '## How cells were read', '');
  for (const h of HEURISTICS) L.push(`- ${h}`);
  L.push('');
  return L.join('\n');
}

function main(argv: string[]): number {
  let inputDir: string | null = null;
  let outDir = DEFAULT_OUT;
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--out') outDir = path.resolve(argv[++i] ?? '');
    else if (argv[i].startsWith('--out=')) outDir = path.resolve(argv[i].slice(6));
    else if (!inputDir) inputDir = path.resolve(argv[i]);
  }
  if (!inputDir || !fs.existsSync(inputDir) || !fs.statSync(inputDir).isDirectory()) {
    console.error('usage: build.ts <inputDir> [--out <dir>]  (input directory missing or not a directory)');
    return 1;
  }
  const res = buildAll(inputDir, outDir);
  const built = res.reports.filter((r) => r.status === 'built').length;
  const skipped = res.reports.filter((r) => r.status === 'skipped');
  console.log(`blueprints: built ${built}, skipped ${skipped.length} → ${path.relative(process.cwd(), outDir) || '.'}`);
  for (const s of skipped) console.log(`  skipped ${s.file}: ${s.reason}`);
  console.log(`  report: ${path.join(path.relative(process.cwd(), outDir) || '.', '_build-report.md')}`);
  return 0;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  process.exitCode = main(process.argv.slice(2));
}
