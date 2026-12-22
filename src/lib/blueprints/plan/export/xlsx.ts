/**
 * Download .xlsx for a blueprint's business plan (§6): every sheet as the grid draws it, formulas
 * live (written exactly as the plan holds them, since the grid's addresses are the workbook's: label
 * in A, unit in B, periods from C, four header rows), assumptions green with the reader's edits in
 * place and marked, section rows navy, the budget year shaded, the long-range plan behind a rule.
 * Excel recalculates on opening.
 *
 * Imported only when the button is pressed, and ExcelJS only then too, as the Finance in Action
 * export does; the colours are the page's own tokens, read the way that export reads them.
 */
import type { Workbook as ExcelWorkbook, Cell as ExcelCell, Borders } from 'exceljs';
import { cellKey, isNum, type Value } from '@/lib/finance-in-action/engine';
import { hslToArgb, paletteFromDocument, type Palette } from '@/lib/finance-in-action/export/xlsx';
import { HEADER_ROWS, type PlanWorkbook } from '../build';
import type { PlanEdits } from '../model';
import { show } from '../format';
import type { PlanFormat } from '../types';

export type PlanPalette = Palette & { navy?: string };

export function planPalette(doc: Document | undefined = typeof document === 'undefined' ? undefined : document): PlanPalette {
  if (!doc) return {};
  const navy = hslToArgb(getComputedStyle(doc.documentElement).getPropertyValue('--bp-navy'));
  return { ...paletteFromDocument(doc), navy };
}

/** Excel's number format for each of the plan's formats: 1,234.5, negatives in parentheses. */
export const NUM_FMT: Record<PlanFormat, string> = {
  int: '#,##0;(#,##0)',
  d1: '#,##0.0;(#,##0.0)',
  d2: '#,##0.00;(#,##0.00)',
  pct: '0.0%;(0.0%)',
  x2: '0.00"×";(0.00"×")',
};

const WIDTH = { label: 46, unit: 10, period: 12 };
const WHITE = 'FFFFFFFF';
const LABEL_COL = 1;
const UNIT_COL = 2;
const FIRST_COL = 3;

const fill = (cell: ExcelCell, argb: string | undefined) => {
  if (argb) cell.fill = { type: 'pattern', pattern: 'solid', fgColor: { argb } };
};

const result = (v: Value | undefined): number | string | boolean | undefined => (v === null || v === undefined || (typeof v === 'object' && 'err' in v) ? undefined : v);

/** Builds the workbook. ExcelJS arrives here, on demand. */
export async function buildPlanWorkbook(wb: PlanWorkbook, values: Map<string, Value>, edits: PlanEdits, title: string, palette: PlanPalette = planPalette()): Promise<ExcelWorkbook> {
  const { default: ExcelJS } = await import('exceljs');
  const book = new ExcelJS.Workbook();
  book.creator = 'dikagustiana.com Industry Blueprints';
  book.calcProperties = { fullCalcOnLoad: true };

  for (const sheet of wb.sheets) {
    const ws = book.addWorksheet(sheet.def.name);
    ws.getColumn(LABEL_COL).width = WIDTH.label;
    ws.getColumn(UNIT_COL).width = WIDTH.unit;
    wb.cols.forEach((_, i) => (ws.getColumn(FIRST_COL + i).width = WIDTH.period));
    ws.views = [{ state: 'frozen', xSplit: UNIT_COL, ySplit: HEADER_ROWS }];
    const lastCol = FIRST_COL + wb.cols.length - 1;

    sheet.def.rows.forEach((row, idx) => {
      const r = idx + 1;
      const xr = ws.getRow(r);
      const cls = row.cls ?? '';
      const section = cls.includes('sec');
      const bold = cls.includes('bold') || r <= 2;
      if (row.label) xr.getCell(LABEL_COL).value = row.label;
      if (row.unit) xr.getCell(UNIT_COL).value = row.unit;
      if (bold) xr.getCell(LABEL_COL).font = { bold: true };
      if (cls.includes('ratio')) xr.getCell(LABEL_COL).font = { italic: true };

      wb.cols.forEach((col, i) => {
        const target = xr.getCell(FIRST_COL + i);
        const key = cellKey(sheet.def.name, col.L, r);
        const pc = wb.cells.get(key);
        if (pc) {
          const v = values.get(key);
          if (pc.kind === 'f') target.value = { formula: pc.f!, result: result(v) } as ExcelCell['value'];
          else if (pc.kind === 'as') target.value = isNum(v) ? v : pc.def ?? null;
          else target.value = pc.v ?? null;
          if (pc.kind === 'f' || pc.kind === 'as' || (pc.kind === 'h' && typeof pc.v === 'number')) target.numFmt = NUM_FMT[pc.fmt];
          if (pc.kind === 'h') target.alignment = { horizontal: 'right' };
          if (pc.kind === 'as') {
            fill(target, palette.assumptionBg);
            target.font = { color: palette.assumptionFg ? { argb: palette.assumptionFg } : undefined };
            const notes = [pc.basis ?? ''];
            if (key in edits && edits[key] !== pc.def) {
              const edge = { style: 'medium', color: palette.edited ? { argb: palette.edited } : undefined } as const;
              target.border = { top: edge, left: edge, bottom: edge, right: edge };
              notes.push(`Diubah di viewer; default ${show(pc.def ?? null, pc.fmt)}.`);
            }
            target.note = notes.filter(Boolean).join('\n');
          } else if (col.fy) {
            fill(target, palette.fy);
          }
          if (bold && pc.kind !== 'as') target.font = { bold: true };
        }
        if (col.first) {
          const left = { style: 'medium', color: palette.navy ? { argb: palette.navy } : undefined } as const;
          target.border = { ...(target.border ?? {}), left } as Partial<Borders>;
        }
        if (cls.includes('total')) target.border = { ...(target.border ?? {}), top: { style: 'thin' } } as Partial<Borders>;
      });

      if (section) {
        for (let c = LABEL_COL; c <= lastCol; c++) {
          const cell = xr.getCell(c);
          fill(cell, palette.navy);
          cell.font = { bold: true, color: { argb: WHITE } };
        }
      }
    });
  }
  book.title = title;
  return book;
}

export const planFileName = (code: string): string => `${code}-business-plan.xlsx`;

/** Builds the workbook and hands it to the browser as a download. Nothing is uploaded. */
export async function downloadPlanWorkbook(wb: PlanWorkbook, values: Map<string, Value>, edits: PlanEdits, title: string): Promise<void> {
  const book = await buildPlanWorkbook(wb, values, edits, title);
  const buffer = await book.xlsx.writeBuffer();
  const blob = new Blob([buffer], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = planFileName(wb.def.code);
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}
