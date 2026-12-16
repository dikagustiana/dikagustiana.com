/**
 * Evaluating a blueprint plan: the workbook's values with the reader's edits applied, its KPIs, and
 * its checks. The arithmetic is the Finance in Action engine's; nothing here computes a figure of
 * its own.
 */
import { Engine, cellKey, isNum, type Value } from '@/lib/finance-in-action/engine';
import { fmtN, rpMiliar, show } from './format';
import type { PlanWorkbook } from './build';
import type { Kpi, KpiContext, PlanFormat } from './types';

/** Assumption cell key → the value the reader typed. */
export type PlanEdits = Record<string, number>;

/** Every cell's value, with the edits in place of their assumptions' defaults. Edits to anything but an assumption are ignored. */
export function evaluatePlan(wb: PlanWorkbook, edits: PlanEdits = {}): Map<string, Value> {
  const engine = new Engine(wb.engineCells);
  for (const [key, value] of Object.entries(edits)) {
    if (wb.cells.get(key)?.kind === 'as') engine.setValue(key, value);
  }
  return engine.recalc();
}

export function valueAt(wb: PlanWorkbook, values: Map<string, Value>, s: string, k: string, L: string): Value {
  const sheet = wb.sheetById[s];
  const r = sheet?.rn[k];
  if (!r) return null;
  return values.get(cellKey(sheet.def.name, L, r)) ?? null;
}

export function kpiContext(wb: PlanWorkbook, values: Map<string, Value>): KpiContext {
  const v = (s: string, k: string, L: string) => valueAt(wb, values, s, k, L);
  return {
    v,
    n: (s, k, L) => {
      const x = v(s, k, L);
      return isNum(x) ? x : null;
    },
    rp: rpMiliar,
    fmt: (x: number | null, f: PlanFormat) => (x === null ? '—' : show(x, f)),
  };
}

export const kpisOf = (wb: PlanWorkbook, values: Map<string, Value>): Kpi[] => wb.def.kpis(kpiContext(wb, values));

export interface CheckResult {
  key: string;
  label: string;
  value: Value;
  /** True when the check is a number within half a rupiah juta's thousandth of zero. */
  ok: boolean;
}

/** The workbook's checks: every row whose key starts with chk, every column it has a cell in. Each must be zero. */
export function checksOf(wb: PlanWorkbook, values: Map<string, Value>): CheckResult[] {
  const out: CheckResult[] = [];
  for (const sheet of wb.sheets) {
    sheet.def.rows.forEach((row, i) => {
      if (!row.k.startsWith('chk')) return;
      for (const c of wb.cols) {
        const key = cellKey(sheet.def.name, c.L, i + 1);
        if (!wb.cells.has(key)) continue;
        const value = values.get(key) ?? null;
        out.push({ key, label: row.label ?? row.k, value, ok: isNum(value) && Math.abs(value) < 5e-4 });
      }
    });
  }
  return out;
}

/** "Checks = 0" or "Checks: 2 tidak nol", for the toolbar status. */
export function checksStatus(checks: CheckResult[]): { ok: boolean; text: string } {
  const bad = checks.filter((c) => !c.ok).length;
  return bad === 0 ? { ok: true, text: `Checks = 0 (${fmtN(checks.length, 0)} sel)` } : { ok: false, text: `Checks: ${bad} tidak nol` };
}
