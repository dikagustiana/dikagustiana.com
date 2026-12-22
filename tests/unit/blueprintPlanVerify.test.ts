/**
 * verify-financial-model on PRD-06's business plan (docs/prd/industry-blueprints §6, §10). The plan has
 * no balance sheet (a P&L, a free-cash-flow build, a capex and debt schedule and a DCF), so the checks
 * that apply are:
 *
 * - formula coverage: every figure outside the Assumptions sheet is a formula, and no formula carries a
 *   hard-coded number other than unit constants;
 * - a second computation: every row of Model details and Investasi, and the DCF, recomputed by hand
 *   (helpers/prd06Independent.ts) equals the engine's value in every column, in all three scenarios;
 * - tie-outs: the loan rolls forward and links period to period, FY 2027 is the sum of its quarters (or
 *   its Q4 balance), expansion funding is loan + equity, net profit bridges to free cash flow, and the
 *   sheet's own checks are zero (18 cells) in every scenario;
 * - 2027 taxed on its full year: the year's tax is MAX(0, its profit before tax) × rate, booked to
 *   date quarter by quarter (the owner's decision, 22 December 2026);
 * - the KPI strip as the mockup publishes it, for Bear, Base and Bull.
 */
import { describe, expect, it } from 'vitest';
import { isNum, type Value } from '@/lib/finance-in-action/engine';
import { checksOf, evaluatePlan, kpisOf, valueAt } from '@/lib/blueprints/plan/model';
import { LETTERS, SCENARIO_KEY, WB, independent } from './helpers/prd06Independent';

const SCENARIOS = [1, 2, 3] as const;
const Q = ['C', 'D', 'E', 'F'];
const FLOW = ['C', 'D', 'E', 'F', 'H', 'I', 'J', 'K'];
const UNIT_CONSTANTS = new Set([0, 1, 100, 1000, 1000000, 365]);

const values = (scenario: number) => evaluatePlan(WB, { [SCENARIO_KEY]: scenario });
const num = (v: Value): number => {
  if (!isNum(v)) throw new Error(`not a number: ${String(v)}`);
  return v;
};
const close = (a: number, b: number) => Math.abs(a - b) <= 1e-6 * Math.max(1, Math.abs(a), Math.abs(b));

describe('PRD-06 plan: formula coverage', () => {
  it('every figure outside Assumptions is a formula; assumptions live on Assumptions only', () => {
    let formulas = 0;
    for (const cell of WB.cells.values()) {
      if (cell.r <= 4) continue; // the period header rows
      if (cell.sheet === 'as') {
        expect(['as', 'f'], cell.key).toContain(cell.kind);
        continue;
      }
      if (cell.kind === 't') {
        expect(cell.v, cell.key).toBe('n.a.');
        continue;
      }
      expect(cell.kind, cell.key).toBe('f');
      formulas++;
    }
    expect(formulas).toBeGreaterThan(400);
  });

  it('no formula hides a figure: the only literals are unit constants and the DCF discount periods', () => {
    const PERIOD: Record<string, number> = { G: 1, H: 2, I: 3, J: 4, K: 5 };
    for (const cell of WB.cells.values()) {
      if (cell.kind !== 'f' || cell.sheet === 'as') continue;
      // The discount period, ^n, is the year's position (2027 = 1 … 2031 = 5), as a hand-built DCF writes it.
      for (const [, p] of cell.f!.matchAll(/\^(\d+)/g)) {
        expect(cell.sheet, cell.key).toBe('sum');
        expect(Number(p), `${cell.key}: ${cell.f}`).toBe(cell.row.k === 'tv' ? 5 : PERIOD[cell.col.L]);
      }
      const stripped = cell.f!.replace(/\^\d+/g, '').replace(/'[^']*'!/g, '').replace(/\$?[A-Z]{1,2}\$?\d+/g, 'R');
      for (const lit of stripped.match(/\d+(\.\d+)?/g) ?? []) expect(UNIT_CONSTANTS.has(Number(lit)), `${cell.key}: ${cell.f}`).toBe(true);
    }
  });

  it('the scenario adjustments are formulas on the scenario cell, and Base adjusts nothing', () => {
    const as = WB.sheetById.as;
    for (const k of ['adjP', 'adjH', 'adjF', 'adjFe']) {
      const cell = [...WB.cells.values()].find((c) => c.sheet === 'as' && c.r === as.rn[k] && c.col.L === 'C')!;
      expect(cell.kind).toBe('f');
      expect(cell.f).toMatch(new RegExp(`^IF\\(C${as.rn.scn}=1,`));
      expect(num(valueAt(WB, values(2), 'as', k, 'C'))).toBe(0);
    }
  });
});

describe('PRD-06 plan: recomputed a second way', () => {
  for (const scenario of SCENARIOS) {
    it(`scenario ${scenario}: every Model details and Investasi row, every column, and the DCF`, () => {
      const v = values(scenario);
      const ind = independent(scenario);
      let compared = 0;
      for (const [sheet, rows] of [['md', ind.md], ['inv', ind.inv]] as const) {
        for (const [k, series] of Object.entries(rows)) {
          LETTERS.forEach((L, i) => {
            const got = num(valueAt(WB, v, sheet, k, L));
            expect(close(got, series[i]), `${sheet}!${k} ${L}: engine ${got}, by hand ${series[i]}`).toBe(true);
            compared++;
          });
        }
      }
      for (const L of ['G', 'H', 'I', 'J', 'K']) {
        expect(close(num(valueAt(WB, v, 'sum', 'pv', L)), ind.sum.pv[LETTERS.indexOf(L as never)])).toBe(true);
      }
      expect(close(num(valueAt(WB, v, 'sum', 'tv', 'K')), ind.tv)).toBe(true);
      expect(close(num(valueAt(WB, v, 'sum', 'ev', 'K')), ind.ev)).toBe(true);
      LETTERS.forEach((L, i) => {
        const d = valueAt(WB, v, 'inv', 'dscr', L);
        if (Number.isNaN(ind.sum.dscr[i])) expect(d).toBe('n.a.');
        else expect(close(num(d), ind.sum.dscr[i]), `dscr ${L}`).toBe(true);
      });
      expect(compared).toBe(40 * LETTERS.length);
    });
  }
});

describe('PRD-06 plan: tie-outs', () => {
  for (const scenario of SCENARIOS) {
    it(`scenario ${scenario}: the loan, FY 2027, the funding, the NP → FCF bridge and the checks`, () => {
      const v = values(scenario);
      const at = (s: string, k: string, L: string) => num(valueAt(WB, v, s, k, L));
      // The loan: open + draw − principal = close, linked period to period, never negative, never over-repaid.
      FLOW.forEach((L, i) => {
        expect(close(at('inv', 'close', L), at('inv', 'open', L) + at('inv', 'draw', L) - at('inv', 'princ', L))).toBe(true);
        if (i > 0) expect(at('inv', 'open', L)).toBe(at('inv', 'close', FLOW[i - 1]));
        expect(at('inv', 'close', L)).toBeGreaterThanOrEqual(0);
        expect(at('inv', 'princ', L)).toBeLessThanOrEqual(at('inv', 'open', L) + 1e-9);
      });
      // FY 2027: flows are the sum of the quarters, balances the Q4 balance.
      for (const k of ['rev', 'gp', 'ebitda', 'ebit', 'np', 'fcf', 'capxC', 'dnwcC', 'taxC']) {
        expect(close(at('md', k, 'G'), Q.reduce((a, L) => a + at('md', k, L), 0)), `md!${k}`).toBe(true);
      }
      expect(at('md', 'nwc', 'G')).toBe(at('md', 'nwc', 'F'));
      expect(at('inv', 'close', 'G')).toBe(at('inv', 'close', 'F'));
      // Funding: the expansion is paid by the loan and the owner's equity, nothing else.
      for (const L of LETTERS) expect(close(at('inv', 'debt', L) + at('inv', 'equity', L), at('inv', 'capx', L))).toBe(true);
      // Net profit to unlevered free cash flow: add back interest and the tax charged, take the tax on EBIT,
      // add depreciation, take capex and the change in working capital.
      for (const L of LETTERS) {
        const bridge =
          at('md', 'np', L) - at('md', 'intC', L) - at('md', 'taxC', L) - at('md', 'ebit', L) * (at('as', 'tax', 'C') / 100) +
          at('md', 'dep', L) + at('md', 'capxC', L) + at('md', 'dnwcC', L);
        expect(close(bridge, at('md', 'fcf', L)), `bridge ${L}`).toBe(true);
      }
      // Depreciation never exceeds the cost depreciated: expansion capex is depreciated from the year after.
      const expansionDep = ['H', 'I', 'J', 'K'].reduce((a, L) => a + at('inv', 'capCum', L) / at('as', 'lifeN', 'C') * (L === 'H' ? 366 : 365) / 365, 0);
      expect(expansionDep).toBeLessThan(at('inv', 'capx', 'H'));
      // The sheet's own checks.
      const checks = checksOf(WB, v);
      expect(checks).toHaveLength(18);
      for (const c of checks) expect(c.ok, `${c.key} = ${String(c.value)}`).toBe(true);
    });
  }
});

describe('PRD-06 plan: 2027 is taxed on its full year', () => {
  const NAME = { 1: 'Bear', 2: 'Base', 3: 'Bull' } as const;
  for (const scenario of SCENARIOS) {
    it(`${NAME[scenario]}: the year's tax is MAX(0, the year's profit before tax) × rate, and to date in each quarter`, () => {
      const v = values(scenario);
      const md = (k: string, L: string) => num(valueAt(WB, v, 'md', k, L));
      const rate = num(valueAt(WB, v, 'as', 'tax', 'C')) / 100;
      expect(md('taxC', 'G')).toBeCloseTo(-Math.max(0, md('ebit', 'G') + md('intC', 'G')) * rate, 9);
      let ebt = 0;
      let booked = 0;
      for (const L of Q) {
        ebt += md('ebit', L) + md('intC', L);
        booked += md('taxC', L);
        expect(booked, L).toBeCloseTo(-Math.max(0, ebt) * rate, 9);
      }
    });
  }

  it('Bear 2027E: tax 63.7 on the year, net profit 225.8 (133.2 and 156.3 with each quarter taxed alone)', () => {
    const v = values(1);
    const r1 = (k: string) => Math.round(num(valueAt(WB, v, 'md', k, 'G')) * 10) / 10;
    expect([r1('taxC'), r1('np')]).toEqual([-63.7, 225.8]);
  });
});

describe('PRD-06 plan: the KPI strip as published', () => {
  it('Bear, Base, Bull', () => {
    const strip = (s: number) => kpisOf(WB, values(s)).map((k) => k.value);
    expect(strip(1)).toEqual(['Rp 65.3 miliar', 'Rp 0.8 miliar', '5.0%', 'Rp 16.6 miliar', '2.54×', 'Rp 8.2 miliar']);
    expect(strip(2)).toEqual(['Rp 70.1 miliar', 'Rp 6.3 miliar', '14.7%', 'Rp 69.5 miliar', '7.40×', 'Rp 8.2 miliar']);
    expect(strip(3)).toEqual(['Rp 74.4 miliar', 'Rp 10.7 miliar', '21.4%', 'Rp 112.0 miliar', '11.31×', 'Rp 8.2 miliar']);
  });
});

describe('PRD-06 Kontribusi: every row cross-foots', () => {
  it('products and kandang exactly; the stated totals within the rounding they declare', async () => {
    const { productContribution, contributionTotals } = await import('@/lib/blueprints/contribution');
    const c = productContribution('PRD-06')!;
    const r1 = (x: number) => Math.round(x * 10) / 10;
    for (const p of c.products) expect(Math.abs(r1(p.revenue - p.cost - p.contribution)), p.product).toBe(0);
    for (const u of c.units) expect(Math.abs(r1(u.revenue - u.costs.reduce((a, b) => a + b, 0) - u.contribution)), u.unit).toBe(0);
    // The owner's decision (2026-12-16): Kandang B is 170.1, its own row's arithmetic, and the Pakan total is
    // 3,737.6, as the source states it. Both are roundings of an unrounded Pakan near 793.35, so three totals
    // sit 0.1 from the rows shown, and the page says so under the table. Σ 617.9 → 249.9 is unchanged.
    expect(c.units[1].contribution).toBe(170.1);
    expect(c.unitTotals).toEqual({ costs: [3737.6, null, null, null], contribution: 617.9 });
    expect(c.rounding?.tolerance).toBe(0.1);
    const t = contributionTotals(c);
    expect(t.gaps).toEqual([
      { where: 'Per kandang, Jumlah Pakan', stated: 3737.6, rows: 3737.7 },
      { where: 'Per kandang, Jumlah Kontribusi', stated: 617.9, rows: 617.8 },
      { where: 'Matriks, Jumlah B', stated: 170.1, rows: 170.2 },
    ]);
    expect([t.products, t.units, t.matrix, t.operatingProfit, t.ties]).toEqual([617.9, 617.9, 617.9, 249.9, true]);
  });

  it('a gap wider than the declared rounding does not tie, and none is allowed without a declaration', async () => {
    const { productContribution, contributionTotals } = await import('@/lib/blueprints/contribution');
    const c = productContribution('PRD-06')!;
    expect(contributionTotals({ ...c, unitTotals: { ...c.unitTotals, contribution: 618.0 } }).ties).toBe(false);
    expect(contributionTotals({ ...c, unitTotals: { ...c.unitTotals, costs: [3737.4, null, null, null] } }).ties).toBe(false);
    const { rounding: _r, ...undeclared } = c;
    expect(contributionTotals(undeclared).ties).toBe(false);
  });
});
