/**
 * Turns a PlanDefinition into a workbook: row numbers, cells, and the engine cells the Finance in
 * Action formula engine evaluates. The mockup's buildWorkbook() did the same in one function; here
 * the generic half lives once and each plan supplies only its rows.
 *
 * Cell keys are the engine's: `<sheet name, lower case>!<col><row>`, `model details!C12`.
 */
import { cellKey, formulaCell, type EngineCell } from '@/lib/finance-in-action/engine';
import type { CellSpec, Col, Helpers, PlanColumn, PlanDefinition, PlanFormat, RowDef, SheetDef, StepLink } from './types';

/** The four header rows every sheet starts with (mockup HDR). Formulas read days from row 4. */
export const HDR = (title: string): RowDef[] => [
  { k: 'hdr1', label: title, cls: 'tag', cell: (c) => ({ h: c.tag }) },
  { k: 'hdr2', label: 'Tahun buku berakhir 31 Desember', cell: (c) => ({ h: c.label }) },
  { k: 'hdr3', label: 'Akhir periode', cell: (c) => ({ h: c.end }) },
  { k: 'hdr4', label: 'Hari dalam periode', fmt: 'int', cell: (c) => ({ h: c.days }) },
];
export const HEADER_ROWS = 4;

export type CellKind = 'f' | 'as' | 't' | 'h';

export interface PlanCell {
  key: string;
  sheet: string;
  r: number;
  col: Col;
  row: RowDef;
  fmt: PlanFormat;
  kind: CellKind;
  /** Formula text, without the leading =. */
  f?: string;
  /** Assumption default. */
  def?: number;
  basis?: string;
  link?: StepLink;
  /** Text or header value. */
  v?: string | number;
}

export interface BuiltSheet {
  def: SheetDef;
  /** Row key → row number (1-based). */
  rn: Record<string, number>;
}

export interface PlanWorkbook {
  def: PlanDefinition;
  cols: Col[];
  sheets: BuiltSheet[];
  sheetById: Record<string, BuiltSheet>;
  /** Lower-case sheet name → sheet. */
  sheetByKeyName: Record<string, BuiltSheet>;
  cells: Map<string, PlanCell>;
  engineCells: Map<string, EngineCell>;
}

export function toCols(columns: PlanColumn[]): Col[] {
  const cols: Col[] = columns.map((c, i) => ({ ...c, i, q: c.tag === 'Budget' && !c.fy, prev: null }));
  // A balance rolls from the column before it, skipping the full-year column; the full-year column rolls from nothing.
  for (const c of cols) {
    if (c.fy) continue;
    const before = cols.slice(0, c.i).reverse().find((p) => !p.fy);
    c.prev = before ?? null;
  }
  return cols;
}

export function buildPlan(def: PlanDefinition): PlanWorkbook {
  const cols = toCols(def.columns);
  const quarters = cols.filter((c) => c.q);
  const qFirst = quarters[0]?.L ?? 'C';
  const qLast = quarters[quarters.length - 1]?.L ?? 'C';
  const sheets: BuiltSheet[] = def.sheets.map((s) => ({ def: s, rn: Object.fromEntries(s.rows.map((r, i) => [r.k, i + 1])) }));
  const sheetById = Object.fromEntries(sheets.map((s) => [s.def.id, s]));
  const sheetByKeyName = Object.fromEntries(sheets.map((s) => [s.def.name.toLowerCase(), s]));

  const rnOf = (s: string, k: string): number => {
    const n = sheetById[s]?.rn[k];
    if (!n) throw new Error(`${def.code}: no row ${k} on sheet ${s}`);
    return n;
  };

  const cells = new Map<string, PlanCell>();
  const engineCells = new Map<string, EngineCell>();
  for (const sheet of sheets) {
    const cur = sheet.def.id;
    const name = sheet.def.name;
    const ref = (s: string) => (s === cur ? '' : `'${sheetById[s].def.name}'!`);
    const h: Helpers = {
      X: (s, k, c) => `${ref(s)}${c.L}${rnOf(s, k)}`,
      XA: (s, k) => `${ref(s)}$C$${rnOf(s, k)}`,
      at: (k, c) => `${c.L}${rnOf(cur, k)}`,
      sumQ: (k) => ({ f: `SUM(${qFirst}${rnOf(cur, k)}:${qLast}${rnOf(cur, k)})` }),
      avgQ: (k) => ({ f: `AVERAGE(${qFirst}${rnOf(cur, k)}:${qLast}${rnOf(cur, k)})` }),
      lastQ: (k) => ({ f: `${qLast}${rnOf(cur, k)}` }),
      days: (c) => `${c.L}${rnOf(cur, 'hdr4')}`,
      rn: (k) => rnOf(cur, k),
      rnOf,
      cols,
    };
    sheet.def.rows.forEach((row, idx) => {
      if (!row.cell) return;
      const r = idx + 1;
      for (const c of cols) {
        const spec: CellSpec | null = row.cell(c, h);
        if (!spec) continue;
        const key = cellKey(name, c.L, r);
        const base = { key, sheet: cur, r, col: c, row, fmt: row.fmt ?? 'd1' };
        if ('f' in spec) {
          cells.set(key, { ...base, kind: 'f', f: spec.f });
          engineCells.set(key, formulaCell(spec.f, name));
        } else if ('as' in spec) {
          cells.set(key, { ...base, kind: 'as', def: spec.as, basis: spec.basis, link: spec.link });
          engineCells.set(key, { kind: 'value', value: spec.as });
        } else if ('t' in spec) {
          cells.set(key, { ...base, kind: 't', v: spec.t });
          engineCells.set(key, { kind: 'value', value: spec.t });
        } else {
          cells.set(key, { ...base, kind: 'h', v: spec.h });
          engineCells.set(key, { kind: 'value', value: spec.h });
        }
      }
    });
  }
  return { def, cols, sheets, sheetById, sheetByKeyName, cells, engineCells };
}

/** Column letter of grid column gc: 0 → A (label), 1 → B (unit), 2… → the period columns. */
export const colLetterOf = (wb: PlanWorkbook, gc: number): string => (gc === 0 ? 'A' : gc === 1 ? 'B' : wb.cols[gc - 2].L);

/** Grid column of a letter: A → 0, B → 1, C… → 2… */
export const gridColOf = (wb: PlanWorkbook, L: string): number => (L === 'A' ? 0 : L === 'B' ? 1 : wb.cols.findIndex((c) => c.L === L) + 2);

/** The key of sheet s, row r, grid column gc. */
export const keyAt = (wb: PlanWorkbook, s: string, r: number, gc: number): string => cellKey(wb.sheetById[s].def.name, colLetterOf(wb, gc), r);

/** Row number of an assumption row, for links into the Assumptions sheet. */
export const assumptionRow = (wb: PlanWorkbook, k: string): number | undefined => wb.sheetById[wb.def.assumptionsSheet]?.rn[k];

/** The label of an assumption row. */
export const assumptionLabel = (wb: PlanWorkbook, k: string): string | undefined =>
  wb.sheetById[wb.def.assumptionsSheet]?.def.rows.find((r) => r.k === k)?.label;
