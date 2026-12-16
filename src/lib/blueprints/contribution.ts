/**
 * Kontribusi with figures (docs/prd/industry-blueprints/README.md §7): per
 * product, per unit and the product × unit matrix, all in Rp juta per month,
 * reconciling to one operating profit.
 *
 * Factory v3 has no per-product data, so figures exist only where a module in
 * src/content/blueprints/contribution/<code>.ts provides them (PRD-06: the
 * mockup's illustrative figures). Every other code shows only the unit view,
 * read as text from its K page (content.ts Contribution).
 *
 * Figures are stored as the source shows them, to one decimal; the page sums
 * them here and shows the check, it does not restate them. The one exception
 * is a total the source states that its rounded rows miss by a rounding
 * (`unitTotals`): it is shown as stated only when the module declares the
 * rounding (`rounding`), the page says so under the table, and the check
 * still refuses any gap wider than the declared tolerance.
 */
import { CODE_SHAPE } from './content';

/** A loss traced to its hidden pair and stage. */
export interface LossCause {
  text: string;
  pair: string;
  /** E4 */
  stage: string;
}

export interface ProductLine {
  product: string;
  /** The product's name in the matrix, when shorter there: "Kotoran ayam". */
  matrixLabel?: string;
  revenue: number;
  cost: number;
  contribution: number;
  cause?: LossCause;
}

export interface UnitLine {
  unit: string;
  /** The unit's own measures, as columns before the money: Kg hasil, FCR. */
  measures: (number | null)[];
  revenue: number;
  /** Cost columns, in the order of `costColumns`. */
  costs: number[];
  contribution: number;
  cause?: LossCause;
}

export interface ReconLine {
  label: string;
  value: number;
  /** A hidden pair the line is traced to. */
  pair?: string;
  stage?: string;
}

export interface ProductContribution {
  code: string;
  /** "kandang" */
  unitLabel: string;
  /** "Kandang" as a column head. */
  unitHead: string;
  /** "Per kandang" */
  unitView: string;
  /** "Matriks produk × kandang" */
  matrixView: string;
  note: string;
  products: ProductLine[];
  /** The unit's own measures; total says whether Jumlah adds them up (kg yes, FCR no). */
  measureColumns: { label: string; decimals: number; total: boolean }[];
  costColumns: string[];
  units: UnitLine[];
  /** Short unit names, the matrix's columns: A, B… in the order of `units`. */
  matrixColumns: string[];
  /** One row per product, one figure per unit, in the order of `products` and `units`. */
  matrix: number[][];
  matrixNote: string;
  /**
   * Totals of the unit view as the source states them, where the sum of the rounded rows differs:
   * a cost column's Jumlah (null: summed from the rows) and Σ contribution, which also starts the
   * reconciliation. Honoured only with `rounding`.
   */
  unitTotals?: { costs?: (number | null)[]; contribution?: number };
  /** The rounding the stated totals carry: the widest gap allowed from the rows, and the note under the table. */
  rounding?: { tolerance: number; note: string };
  /** The worst unit, revenue to contribution. */
  waterfall: { title: string; lines: { label: string; value: number }[] };
  /** Lines after Σ contribution, down to operating profit. */
  reconciliation: ReconLine[];
  operatingProfitLabel: string;
  actions: string[];
  liveNote: string;
}

const modules = import.meta.glob<ProductContribution>('/src/content/blueprints/contribution/*.ts', { eager: true, import: 'default' });

const byCode = new Map(
  Object.entries(modules)
    .map(([path, mod]) => [path.split('/').pop()!.replace(/\.ts$/, ''), mod] as const)
    .filter(([code]) => CODE_SHAPE.test(code)),
);

export const productContribution = (code: string): ProductContribution | undefined => byCode.get(code);
export const hasProductContribution = (code: string): boolean => byCode.has(code);

/** Sums to one decimal, so 0.1 + 0.2 reads 0.3. */
export const sum1 = (xs: number[]): number => Math.round(xs.reduce((s, x) => s + x, 0) * 10) / 10;

/** A total that is not the sum of the rows it heads, and by how much. */
export interface TotalGap {
  where: string;
  stated: number;
  rows: number;
}

export interface ContributionTotals {
  products: number;
  /** Σ per unit: the stated total where there is one, else the rows' sum. */
  units: number;
  matrix: number;
  operatingProfit: number;
  /** The unit view's cost Jumlah, stated or summed, in the order of `costColumns`. */
  unitCosts: number[];
  /** Every total that differs from its rows, within the declared rounding or not. */
  gaps: TotalGap[];
  /**
   * Σ per product = Σ per unit = Σ matrix, every matrix row foots to its product, and every gap
   * (a matrix column against its unit, a stated total against its rows) is within the declared
   * rounding; with none declared, no gap at all.
   */
  ties: boolean;
}

export function contributionTotals(c: ProductContribution): ContributionTotals {
  const stated = c.unitTotals ?? {};
  const tolerance = c.rounding?.tolerance ?? 0;
  const gaps: TotalGap[] = [];
  const total = (where: string, given: number | null | undefined, rows: number): number => {
    if (given == null || given === rows) return rows;
    gaps.push({ where, stated: given, rows });
    return given;
  };
  const products = sum1(c.products.map((p) => p.contribution));
  const unitCosts = c.costColumns.map((h, i) => total(`Per ${c.unitLabel}, Jumlah ${h}`, stated.costs?.[i], sum1(c.units.map((u) => u.costs[i]))));
  const units = total(`Per ${c.unitLabel}, Jumlah Kontribusi`, stated.contribution, sum1(c.units.map((u) => u.contribution)));
  const matrix = sum1(c.matrix.flat());
  const rowsFoot = c.matrix.every((row, i) => sum1(row) === c.products[i]?.contribution);
  c.units.forEach((u, j) => total(`Matriks, Jumlah ${c.matrixColumns[j]}`, u.contribution, sum1(c.matrix.map((row) => row[j]))));
  const operatingProfit = sum1([units, ...c.reconciliation.map((r) => r.value)]);
  const withinRounding = gaps.every((g) => Math.abs(g.stated - g.rows) <= tolerance + 1e-9);
  return { products, units, matrix, operatingProfit, unitCosts, gaps, ties: products === units && units === matrix && rowsFoot && withinRounding };
}
