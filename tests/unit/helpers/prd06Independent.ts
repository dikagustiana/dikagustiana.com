/**
 * PRD-06's business plan recomputed by hand, in plain arithmetic over the raw drivers, without the
 * Finance in Action engine or the plan's formula strings (verify-financial-model §5: re-perform the
 * calculation a different way). tests/unit/blueprintPlanVerify.test.ts compares it with the engine's
 * values cell by cell for every scenario.
 *
 * The drivers are read from the built workbook's assumption defaults (column by column), so a change to
 * a default flows into both sides; a change to a formula shows up as a difference.
 */
import { cellKey } from '@/lib/finance-in-action/engine';
import { buildPlan, type PlanWorkbook } from '@/lib/blueprints/plan/build';
import PRD06 from '@/content/blueprints/plans/PRD-06';

export const WB: PlanWorkbook = buildPlan(PRD06);
/** C–F quarters, G FY 2027, H–K plan years. */
export const LETTERS = ['C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K'] as const;
const Q = [0, 1, 2, 3];
const Y = [5, 6, 7, 8];
const PERIODS = [...Q, ...Y];
const DAYS = [90, 91, 92, 92, 365, 366, 365, 365, 365];

function assumption(k: string, i: number, edits: Record<string, number>): number {
  const sheet = WB.sheetById.as;
  const r = sheet.rn[k];
  const key = cellKey(sheet.def.name, LETTERS[i], r);
  if (key in edits) return edits[key];
  const cell = WB.cells.get(key);
  if (!cell || cell.kind !== 'as') throw new Error(`no assumption ${key}`);
  return cell.def as number;
}

export type Series = number[];
export interface Independent {
  md: Record<string, Series>;
  inv: Record<string, Series>;
  sum: Record<string, Series>;
  ev: number;
  tv: number;
}

/** The scenario key the reader edits: Assumptions!C6. */
export const SCENARIO_KEY = cellKey(WB.sheetById.as.def.name, 'C', WB.sheetById.as.rn.scn);

export function independent(scenario: 1 | 2 | 3): Independent {
  const edits = { [SCENARIO_KEY]: scenario };
  const A = (k: string) => (i: number) => assumption(k, i, edits);
  const one = (k: string) => assumption(k, 0, edits);
  // Scenario adjustments, as the Assumptions sheet states them (Bear, Bull; Base nothing).
  const adj = { adjP: [-0.05, 0.05], adjH: [-2, 1], adjF: [0.05, -0.03], adjFe: [0.05, -0.03] };
  const pick = (k: keyof typeof adj) => (scenario === 1 ? adj[k][0] : scenario === 3 ? adj[k][1] : 0);
  const [adjP, adjH, adjF, adjFe] = [pick('adjP'), pick('adjH'), pick('adjF'), pick('adjFe')];
  const tax = one('tax') / 100;
  const n = 9;
  const z = () => new Array<number>(n).fill(0);
  const md: Record<string, Series> = {};
  const inv: Record<string, Series> = {};
  for (const k of ['pop', 'hdp', 'w', 'ton', 'price', 'revE', 'revA', 'rev', 'fcr', 'feedP', 'feedC', 'docC', 'ovkC', 'upahC', 'gp', 'ovhC', 'ebitda', 'depC', 'ebit', 'intC', 'taxC', 'np', 'nopat', 'dep', 'capxC', 'nwc', 'dnwcC', 'fcf'])
    md[k] = z();
  for (const k of ['capx', 'mcap', 'capCum', 'mcCum', 'dep', 'open', 'draw', 'princ', 'int', 'close', 'debt', 'equity']) inv[k] = z();

  // Periods in order; the FY column is filled from its quarters afterwards.
  let capCum = 0, mcCum = 0, debt = 0, prevNwc: number | null = null;
  // 2027 is taxed on its full year (the owner's decision, 22 December 2026): each quarter books the
  // tax on the year's profit to date, less what the earlier quarters booked, so a quarter's loss
  // shelters the later quarters' profit and the year's tax is MAX(0, the year's profit) × rate.
  let ytdEbt = 0, ytdBooked = 0;
  for (const i of PERIODS) {
    const d = DAYS[i];
    const pop = A('pop')(i), hdp = A('hdp')(i) + adjH, w = A('w')(i);
    const ton = (pop * hdp) / 100 * w * d / 1e6;
    const price = A('price')(i) * (1 + adjP);
    const revE = (ton * price) / 1000;
    const revA = (A('afkir')(i) * A('hafk')(i)) / 1e6;
    const fcr = A('fcr')(i) + adjF;
    const feedP = A('feed')(i) * (1 + adjFe);
    const feedC = -(ton * fcr * feedP) / 1000;
    const docC = -(ton * A('doc')(i)) / 1000;
    const ovkC = -(ton * A('ovk')(i)) / 1000;
    const upahC = -(pop * d * A('upah')(i)) / 1e6;
    const rev = revE + revA;
    const gp = rev + feedC + docC + ovkC + upahC;
    const ovhC = -A('ovh')(i);
    const ebitda = gp + ovhC;
    const capx = A('capx')(i), mcap = A('mcap')(i);
    // Straight line: existing assets, expansion from the period after it is spent, maintenance from the period it is.
    const dep = (one('depOld') + capCum / one('lifeN') + (mcCum + mcap) / one('lifeM')) * d / 365;
    const ebit = ebitda - dep;
    const open = debt;
    const draw = capx * one('loan') / 100;
    const princ = Math.min(open, capCum * one('loan') / 100 / one('tenor') * d / 365);
    const int = open * one('rate') / 100 * d / 365;
    const close = open + draw - princ;
    let taxC: number;
    if (Q.includes(i)) {
      ytdEbt += ebit - int;
      const owed = -Math.max(0, ytdEbt) * tax;
      taxC = owed - ytdBooked;
      ytdBooked = owed;
    } else taxC = -Math.max(0, ebit - int) * tax;
    const np = ebit - int + taxC;
    const nwc = rev * 365 / d * one('nwc') / 100;
    const dnwcC = prevNwc === null ? 0 : -(nwc - prevNwc);
    const nopat = ebit * (1 - tax);
    const fcf = nopat + dep - (capx + mcap) + dnwcC;
    const put = (o: Record<string, Series>, vals: Record<string, number>) => {
      for (const [k, v] of Object.entries(vals)) o[k][i] = v;
    };
    put(md, { pop, hdp, w, ton, price, revE, revA, rev, fcr, feedP, feedC, docC, ovkC, upahC, gp, ovhC, ebitda, depC: -dep, ebit, intC: -int, taxC, np, nopat, dep, capxC: -(capx + mcap), nwc, dnwcC, fcf });
    put(inv, { capx, mcap, capCum, mcCum, dep, open, draw, princ, int, close, debt: draw, equity: capx - draw });
    capCum += capx;
    mcCum += mcap;
    debt = close;
    prevNwc = nwc;
  }
  // FY 2027 (G): flows summed, rates averaged, balances at Q4, roll-forward bases at Q1.
  const G = 4;
  const sumQ = (s: Series) => Q.reduce((a, i) => a + s[i], 0);
  const avgQ = (s: Series) => sumQ(s) / 4;
  for (const k of ['ton', 'revE', 'revA', 'rev', 'feedC', 'docC', 'ovkC', 'upahC', 'gp', 'ovhC', 'ebitda', 'depC', 'ebit', 'intC', 'taxC', 'np', 'nopat', 'dep', 'capxC', 'dnwcC', 'fcf']) md[k][G] = sumQ(md[k]);
  for (const k of ['pop', 'hdp', 'w', 'fcr', 'feedP']) md[k][G] = avgQ(md[k]);
  md.price[G] = md.revE[G] * 1000 / md.ton[G];
  md.nwc[G] = md.nwc[3];
  for (const k of ['capx', 'mcap', 'dep', 'draw', 'princ', 'int', 'debt', 'equity']) inv[k][G] = sumQ(inv[k]);
  inv.capCum[G] = inv.capCum[0];
  inv.mcCum[G] = inv.mcCum[0];
  inv.open[G] = inv.open[0];
  inv.close[G] = inv.close[3];
  // The FY row recomputes subtotals over its own summed lines, as the sheet does; they equal the sums.
  md.gp[G] = md.rev[G] + md.feedC[G] + md.docC[G] + md.ovkC[G] + md.upahC[G];
  md.ebitda[G] = md.gp[G] + md.ovhC[G];
  md.ebit[G] = md.ebitda[G] + md.depC[G];
  md.np[G] = md.ebit[G] + md.intC[G] + md.taxC[G];
  md.nopat[G] = md.ebit[G] * (1 - tax);
  md.fcf[G] = md.nopat[G] + md.dep[G] + md.capxC[G] + md.dnwcC[G];

  const dscr = LETTERS.map((_, i) => (inv.princ[i] + inv.int[i] > 0 ? (md.ebitda[i] + md.taxC[i]) / (inv.princ[i] + inv.int[i]) : NaN));
  // DCF: 2027 is year 1, 2031 year 5, discounted at the end of each year; Gordon terminal value on 2031.
  const wacc = one('wacc') / 100, g = one('g') / 100;
  const pv = LETTERS.map((_, i) => (i >= G ? md.fcf[i] / (1 + wacc) ** (i - 3) : NaN));
  const tv = (md.fcf[8] * (1 + g)) / (wacc - g) / (1 + wacc) ** 5;
  const ev = [G, ...Y].reduce((a, i) => a + pv[i], 0) + tv;
  const sum: Record<string, Series> = {
    rev: md.rev, gp: md.gp, ebitda: md.ebitda, ebit: md.ebit, np: md.np, fcf: md.fcf, capex: md.capxC, debt: inv.close, dscr, pv,
  };
  return { md, inv, sum, ev, tv };
}
