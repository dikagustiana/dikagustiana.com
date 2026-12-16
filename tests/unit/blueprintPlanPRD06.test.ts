/**
 * PRD-06's business plan is the approved mockup's, exactly (docs/prd/industry-blueprints/README.md
 * §6: "PRD-06 is ported exactly from the mockup's buildWorkbook()").
 *
 * The mockup's own code is the reference: this file runs the script committed in
 * docs/prd/industry-blueprints/mockup/Detail.dc.html in a VM, builds its workbook, evaluates it
 * with its own engine, and compares every cell with the ported spec evaluated by the Finance in
 * Action engine: kind, formula text, default, basis, step link, format, row metadata and value.
 * The KPI strip is compared as text, for each scenario and after an edit.
 */
import { describe, it, expect } from 'vitest';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import vm from 'node:vm';
import plan from '@/content/blueprints/plans/PRD-06';
import { buildPlan } from '@/lib/blueprints/plan/build';
import { checksOf, evaluatePlan, kpisOf } from '@/lib/blueprints/plan/model';
import { cellKey } from '@/lib/finance-in-action/engine';

interface MockCell {
  kind: 'f' | 'as' | 't' | 'h';
  f?: string;
  def?: number;
  basis?: string;
  link?: [string, string];
  fmt: string;
  row: { label?: string; unit?: string; cls?: string };
}
interface MockComponent {
  state: { over: Record<string, number> };
  wb: { cells: Map<string, MockCell>; ORDER: string[]; SH: Record<string, string>; ROWS: Record<string, { k: string; label?: string; unit?: string; cls?: string; fmt?: string }[]> };
  evaluate: (cells: Map<string, MockCell>, over: Record<string, number>) => Map<string, unknown>;
  renderVals: () => { kpi: Record<string, string> };
}

function mockup(): MockComponent {
  const html = readFileSync(join(__dirname, '../../docs/prd/industry-blueprints/mockup/Detail.dc.html'), 'utf8');
  const m = /<script type="text\/x-dc"[^>]*>([\s\S]*?)<\/script>/.exec(html);
  if (!m) throw new Error('the mockup no longer carries its component script');
  const ctx = vm.createContext({});
  const Component = vm.runInContext(`class DCLogic { constructor(p) { this.props = p; } setState() {} }\n${m[1]}\nComponent;`, ctx);
  return new Component({}) as MockComponent;
}

/** 'Model details!C12' → the engine's 'model details!C12'. */
const keyOf = (mockKey: string) => {
  const i = mockKey.lastIndexOf('!');
  const [, col, row] = /^([A-Z]+)(\d+)$/.exec(mockKey.slice(i + 1))!;
  return cellKey(mockKey.slice(0, i), col, Number(row));
};

const close = (a: unknown, b: unknown) =>
  typeof a === 'number' && typeof b === 'number' ? Math.abs(a - b) <= 1e-9 * Math.max(1, Math.abs(a)) : JSON.stringify(a) === JSON.stringify(b);

const M = mockup();
const wb = buildPlan(plan);

describe('PRD-06 business plan: the mockup, ported', () => {
  it('has the mockup sheets, in order, with the same rows', () => {
    expect(wb.sheets.map((s) => s.def.id)).toEqual(M.wb.ORDER);
    for (const s of M.wb.ORDER) {
      expect(wb.sheetById[s].def.name).toBe(M.wb.SH[s]);
      const mine = wb.sheetById[s].def.rows.map((r) => [r.k, r.label ?? '', r.unit ?? '', r.cls ?? '', r.fmt ?? '']);
      const theirs = M.wb.ROWS[s].map((r) => [r.k, r.label ?? '', r.unit ?? '', r.cls ?? '', r.fmt ?? '']);
      expect(mine).toEqual(theirs);
    }
  });

  it('has the same cells: kind, formula, default, basis, step link and format', () => {
    expect(wb.cells.size).toBe(M.wb.cells.size);
    for (const [k, mc] of M.wb.cells) {
      const pc = wb.cells.get(keyOf(k));
      expect(pc, k).toBeDefined();
      expect([k, pc!.kind, pc!.fmt]).toEqual([k, mc.kind, mc.fmt]);
      if (mc.kind === 'f') expect([k, pc!.f]).toEqual([k, mc.f]);
      if (mc.kind === 'as') expect([k, pc!.def, pc!.basis, pc!.link ?? null]).toEqual([k, mc.def, mc.basis, mc.link ?? null]);
    }
  });

  for (const [name, over] of [
    ['Base, as published', {}],
    ['Bear (scenario 1)', { 'Assumptions!C6': 1 }],
    ['Bull (scenario 3)', { 'Assumptions!C6': 3 }],
    ['an edited FCR', { 'Assumptions!H15': 2.4 }],
  ] as [string, Record<string, number>][]) {
    it(`evaluates to the mockup's values and KPIs: ${name}`, () => {
      const theirs = M.evaluate(M.wb.cells, over);
      const edits = Object.fromEntries(Object.entries(over).map(([k, v]) => [keyOf(k), v]));
      const mine = evaluatePlan(wb, edits);
      const off = [...M.wb.cells.keys()].filter((k) => !close(theirs.get(k), mine.get(keyOf(k))));
      expect(off).toEqual([]);

      M.state.over = over;
      const kpi = M.renderVals().kpi;
      expect(kpisOf(wb, mine).flatMap((x) => [x.value, x.sub])).toEqual([
        kpi.rev, kpi.revS, kpi.np, kpi.npS, kpi.emg, kpi.emgS, kpi.ev, kpi.evS, kpi.dscr, kpi.dscrS, kpi.capex, kpi.capexS,
      ]);
      M.state.over = {};
    });
  }

  it('reads, as published, what the mockup shows', () => {
    const k = kpisOf(wb, evaluatePlan(wb));
    expect(k.map((x) => [x.label, x.value, x.sub])).toEqual([
      ['Pendapatan 2031E', 'Rp 70.1 miliar', '+1.8% dari 2030'],
      ['Laba bersih 2031E', 'Rp 6.3 miliar', '+0.5% dari 2030'],
      ['Margin EBITDA 2031E', '14.7%', 'EBITDA Rp 10.3 miliar'],
      ['Nilai usaha (DCF)', 'Rp 69.5 miliar', 'WACC 12.0%, terminal 3.0%'],
      ['DSCR terendah', '7.40×', 'selama cicilan 2029–2031'],
      ['Total capex 2027–2031', 'Rp 8.2 miliar', 'skenario Base'],
    ]);
  });

  it('checks are zero in every scenario', () => {
    for (const scn of [1, 2, 3]) {
      const checks = checksOf(wb, evaluatePlan(wb, { [cellKey('Assumptions', 'C', 6)]: scn }));
      // chk1 in all nine columns, chk2 in the eight that are not the full year, chk3 in the full year.
      expect(checks.length).toBe(18);
      expect(checks.filter((c) => !c.ok)).toEqual([]);
    }
  });

  it('every operating driver names a step PRD-06 has, and every stage feed and tree link names an assumption row', async () => {
    const bp = (await import('@/content/blueprints/PRD-06.json')).default;
    const steps = new Set(bp.stages.flatMap((s: { steps: { ref: string }[] }) => s.steps.map((x) => x.ref)));
    for (const c of wb.cells.values()) if (c.link) expect(steps.has(`${c.link[0]}.${c.link[1]}`), c.key).toBe(true);
    const asRows = new Set(Object.keys(wb.sheetById.as.rn));
    for (const ks of Object.values(plan.feeds)) for (const k of ks) expect(asRows.has(k), k).toBe(true);
    for (const k of Object.values(plan.treeLinks)) expect(asRows.has(k), k).toBe(true);
    const nodes = new Set(bp.driverTree.nodes.map((n: { vertexId: string }) => n.vertexId.replace(/^tree:/, '')));
    for (const k of Object.keys(plan.treeLinks)) expect(nodes.has(k), k).toBe(true);
  });
});
