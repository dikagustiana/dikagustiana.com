/**
 * A blueprint's business plan (docs/prd/industry-blueprints/README.md §6), as the typed spec in
 * src/content/blueprints/plans/<code>.ts declares it.
 *
 * The shape is the approved mockup's buildWorkbook() (mockup/Detail.dc.html), typed: a list of
 * columns, sheets of rows, and per row a function that says what each column's cell holds. Row
 * numbers are assigned by the builder before any cell function runs, so a formula can name any row
 * of any sheet by its key, as the mockup's X / XA / at helpers did.
 */

/** How a number shows: int 1,234; d1 1,234.5; d2 2.15; pct a fraction as 12.3%; x2 1.85×. */
export type PlanFormat = 'int' | 'd1' | 'd2' | 'pct' | 'x2';

/** tag: the sheet-title header row; sec: navy section row; blank; bold; total: rule above; ratio: italic, indented. */
export type RowClass = 'tag' | 'sec' | 'blank' | 'bold' | 'total' | 'ratio';

export interface PlanColumn {
  /** Column letter, from C. */
  L: string;
  /** "Q1 27E", "2027E" */
  label: string;
  /** "Budget", "Plan" */
  tag: string;
  /** "31/03/27" */
  end: string;
  days: number;
  /** The budget year's full-year column, shaded. */
  fy?: boolean;
  /** A plan year. */
  yr?: boolean;
  /** The first plan year: a navy rule on its left. */
  first?: boolean;
}

/** A column with its position: i from 0 (C); q a budget quarter; prev the column a balance rolls from. */
export interface Col extends PlanColumn {
  i: number;
  q: boolean;
  prev: Col | null;
}

/** A process step a driver is measured at: stage and step number, ['E2', '1'] for PR-E2.1. */
export type StepLink = readonly [stage: string, step: string];

export type CellSpec =
  | { f: string }
  | { as: number; basis: string; link?: StepLink }
  | { t: string }
  | { h: string | number };

export interface Helpers {
  /** A reference to row k of sheet s in column c, sheet-qualified when s is not the current sheet. */
  X: (s: string, k: string, c: Col) => string;
  /** An absolute reference to column C of row k of sheet s: the one-off assumptions. */
  XA: (s: string, k: string) => string;
  /** A reference to row k of the current sheet in column c. */
  at: (k: string, c: Col) => string;
  sumQ: (k: string) => CellSpec;
  avgQ: (k: string) => CellSpec;
  lastQ: (k: string) => CellSpec;
  /** The column's days-in-period cell (row 4). */
  days: (c: Col) => string;
  /** Row number of row k of the current sheet. */
  rn: (k: string) => number;
  /** Row number of row k of sheet s. */
  rnOf: (s: string, k: string) => number;
  cols: readonly Col[];
}

export interface RowDef {
  k: string;
  label?: string;
  unit?: string;
  fmt?: PlanFormat;
  cls?: string;
  cell?: (c: Col, h: Helpers) => CellSpec | null;
}

export interface SheetDef {
  /** Short id: sum, md, as, inv. */
  id: string;
  /** The sheet's name, as tabs, formulas and the download show it. */
  name: string;
  /** The note under the tabs. */
  note: string;
  rows: RowDef[];
}

/** One KPI tile, worked out from the evaluated workbook. */
export interface Kpi {
  label: string;
  value: string;
  sub: string;
}

export interface KpiContext {
  /** The value of row k of sheet s in column L. */
  v: (s: string, k: string, L: string) => number | string | boolean | null | { err: string };
  /** The number of row k of sheet s in column L, or null. */
  n: (s: string, k: string, L: string) => number | null;
  /** Rp {v / 1000, 1 dp} miliar, or — */
  rp: (v: number | null) => string;
  fmt: (v: number | null, f: PlanFormat) => string;
}

export interface PlanDefinition {
  code: string;
  columns: PlanColumn[];
  /** In tab order. */
  sheets: SheetDef[];
  /** The sheet assumptions live on; only its assumption cells can be edited. */
  assumptionsSheet: string;
  /** The scenario cell: sheet id and row key; column C. */
  scenario: { sheet: string; row: string; labels: Record<number, string> };
  /** The sheet and cell the viewer opens at. */
  start: { sheet: string; row: number; col: number };
  kpis: (k: KpiContext) => Kpi[];
  /** Per stage, the assumption rows born there, in the order the Process tab lists them. */
  feeds: Record<string, string[]>;
  /** Driver-tree node key (the part after "tree:") → the assumption row its leaf opens. */
  treeLinks: Record<string, string>;
}
