/**
 * "The model" grid (brief §5.3; sheet-first PRD R2.3): a sheet laid out as
 * the downloaded workbook lays it out, its column letters over it and its row
 * numbers beside it, so every address on screen is the workbook's (K2). The
 * period header is row 1, column A the label, column B the unit. The letters,
 * the header, the row numbers and columns A and B stay put while the cells
 * scroll inside the grid's own area (B only from a small tablet up: on a
 * phone it would leave no room for a period). The financial-year column is
 * shaded, forecasts start at a dashed rule, ratio rows are italic.
 *
 * Rows close up to 28px under a mouse or a trackpad and stay 44px under a
 * finger (D-S3); zoom scales the type, the rows and the period columns. On
 * opening, the grid scrolls so the latest reported quarter and the forecast
 * are in view (D-S7).
 *
 * One tab stop for the grid; arrows, Home and End move the selection; Enter,
 * F2 or a double click edits an assumption in place. The Checks sheet
 * (D-S4) is drawn by the same grid, read-only: its Cell column goes to the
 * checked cell.
 *
 * The grid draws from a GridModel: the rows, the columns, each cell's text
 * and kind, and the selection. A Finance in Action sheet is turned into one
 * here (gridModelOf), so the viewer passes its ModelView as before; another
 * workbook, an Industry Blueprint's business plan, passes its own. Such a
 * model may draw its first rows as the sheet's own header rows, frozen under
 * the letters in place of the grid's header row; mark section, bold, muted
 * and indented rows; draw a solid rule before a column; and make columns A
 * and B selectable cells. Its editing may start when a figure is typed and
 * move the selection on as the editor closes.
 */
import { memo, useCallback, useEffect, useLayoutEffect, useMemo, useRef, useState, type CSSProperties, type KeyboardEvent, type MutableRefObject, type ReactNode } from 'react';
import { CELL_KINDS, SHEETS, byId } from '@/lib/finance-in-action/constants';
import { ADDRESSING } from '@/lib/finance-in-action/contract/types';
import { COPY } from '@/lib/finance-in-action/copy';
import { isNum, type Value } from '@/lib/finance-in-action/engine/engine';
import { EMPTY, formatForRow, formatNumber, formatPercent } from '@/lib/finance-in-action/format';
import { LEGEND_SAMPLE, LIMITS, PERCENT } from '@/lib/finance-in-action/layout';
import { rowNumber } from '@/lib/finance-in-action/model/workbook';
import { CHECK_COLUMNS, CHECKS_SHEET, checksHeader, type CheckRow, type ViewSheetId } from '@/lib/finance-in-action/view/checksSheet';
import { columnLetters, letters } from '@/lib/finance-in-action/view/sheetAddress';
import { cn } from '@/lib/utils';
import type { ModelView } from './useModelView';

/** What a later layer (the lens, an edit) adds to a cell. */
export interface CellDecoration {
  className?: string;
  /** Shown before the value, aria-hidden; the meaning is in `label`. */
  glyph?: string;
  /** A second line under the value: a delta. */
  note?: ReactNode;
  /** Words for assistive technology. */
  label?: string;
  flash?: boolean;
}

/** Where the selection goes as an editor closes: down a row (Enter), across a column (Tab). */
export interface GridMove {
  dr: number;
  dc: number;
}

export interface GridEditing {
  /** True when this key may be edited. */
  canEdit: (key: string) => boolean;
  /**
   * Renders the editor in place of the value. `initial` is the character typed to open it, when
   * typing opened it; `close` may move the selection on from the cell.
   */
  editor: (key: string, close: (move?: GridMove) => void, initial?: string) => ReactNode;
  /** Typing a figure on an editable cell opens its editor with that figure. */
  typeToEdit?: boolean;
  /** Called when Enter, F2 or a typed figure asks to edit a cell that cannot be edited. */
  refuse?: (key: string | undefined) => void;
}

/**
 * A place in the grid: a row of the sheet and a column after A and B. With
 * `labelCells`, column A is -2 and column B is -1.
 */
export interface GridPlace {
  r: number;
  c: number;
}

/** A column of values. */
export interface GridColumn {
  id: string;
  label: string;
  /** The financial year: shaded. */
  fy?: boolean;
  /** A forecast period: italic in the header row. */
  forecast?: boolean;
}

/** How a row is drawn: a total's rule, a ratio's italics, bold figures, a navy section band, muted grey, an indented label. */
export type GridRowStyle = 'total' | 'ratio' | 'bold' | 'section' | 'muted' | 'indent';

export interface GridRow {
  id: string;
  /** The row's number in the workbook. */
  n: number;
  label: string;
  unit: string;
  styles?: readonly GridRowStyle[];
}

/** A cell as the grid draws it. */
export interface GridCellView {
  text: string;
  /** The kind's colours, and any of the model's own. */
  className?: string;
  /** The kind in words, for assistive technology. */
  kind: string;
}

export interface GridModel {
  /** The id of the tab that names this grid. */
  tabId: string;
  /** The sheet's name, for the grid's accessible name. */
  label: string;
  /** Column A's and B's heads in the grid's own header row. */
  corner: string;
  unitHead: string;
  columns: GridColumn[];
  rows: GridRow[];
  /** Each place's cell key, by row then column; undefined where there is no cell. */
  keys: (string | undefined)[][];
  /** What a place shows. Kept stable between renders unless the values change. */
  cell: (key: string | undefined, r: number, c: number) => GridCellView;
  selected: GridPlace | null;
  select: (at: GridPlace, key: string | undefined) => void;
  /** The first forecast column: a dashed rule before it. -1 for none. */
  firstForecast: number;
  /** A solid rule before this column (a blueprint's long-range plan). */
  ruleAt?: number;
  /** The column brought into view on opening; -1 for none. */
  openAt: number;
  /** Words after a forecast's and the year's letter. Default true. */
  markColumns?: boolean;
  /** The first rows are the sheet's own header rows, frozen under the letters; the grid draws no header row of its own. */
  headerRows?: number;
  /** Columns A and B are cells that can be selected. */
  labelCells?: boolean;
  /** Classes setting --fia-col-a and --fia-col-b, in place of the viewer's (a short unit column needs less than B's 10rem). */
  columnWidths?: string;
}

/** The Checks sheet's rows, where the grid's cursor is on it, and where its Cell column goes. */
export interface GridChecks {
  rows: CheckRow[];
  cursor: GridPlace | null;
  onCursor: (at: GridPlace) => void;
  onOpen: (key: string) => void;
}

export const LEGEND_LABEL = 'Cell legend';

/** The sample each legend chip carries, in the house format: words and a figure, never colour alone. */
const LEGEND_SAMPLES: Record<string, string> = {
  sourced: formatNumber(LEGEND_SAMPLE.figure),
  formula: formatNumber(LEGEND_SAMPLE.figure),
  assumption: formatPercent(LEGEND_SAMPLE.rate),
  missing: EMPTY,
};

export function CellLegend() {
  return (
    <ul className="flex flex-wrap items-center gap-1.5 text-xs text-foreground" aria-label={LEGEND_LABEL}>
      {CELL_KINDS.map((k) => (
        <li key={k.id} title={k.means} className="inline-flex items-center gap-1.5 rounded-sm border border-border bg-background px-1.5 py-0.5">
          <span aria-hidden="true" className={cn('rounded-sm px-0.5 font-medium tabular-nums', k.className)}>
            {LEGEND_SAMPLES[k.id]}
          </span>
          {COPY.legend[k.id]}
          <span className="sr-only">: {k.means}</span>
        </li>
      ))}
    </ul>
  );
}

/**
 * Rows: a 44px target under a finger, a 28px row (its rule included) under a
 * mouse (D-S3), and never a target under 24px however far it is zoomed out.
 */
const ROW_H = 'min-h-[max(2.75rem,calc(2.75rem*var(--fia-grid-scale)))] pointer-fine:min-h-[max(1.5rem,calc(1.75rem*var(--fia-grid-scale)-1px))]';
const CELL = 'border-b border-r border-border';
const FOCUS = 'focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-ring';
/** The row numbers' column and column A, frozen on every screen. */
/** The label and unit columns' widths: narrow on a phone, wider from sm (A) and lg (B). */
const COLUMN_WIDTHS = '[--fia-col-a:9rem] [--fia-col-b:8rem] sm:[--fia-col-a:14rem] lg:[--fia-col-b:10rem]';
const STICK_NUM = 'sticky left-0 w-[var(--fia-col-num)] min-w-[var(--fia-col-num)]';
const STICK_A = 'sticky left-[var(--fia-col-num)] w-[var(--fia-col-a)] min-w-[var(--fia-col-a)] max-w-[var(--fia-col-a)]';
/** Column B, frozen from a small tablet up. */
const STICK_B = 'sm:sticky sm:left-[calc(var(--fia-col-num)+var(--fia-col-a))] sm:w-[var(--fia-col-b)] sm:min-w-[var(--fia-col-b)] sm:max-w-[var(--fia-col-b)]';
const HEAD_TOP = 'sticky top-[var(--fia-letters-h)]';
const LETTER = 'h-[var(--fia-letters-h)] whitespace-nowrap px-1 text-center text-[11px] font-normal leading-none tabular-nums';
const NUMBER = 'px-1 text-center text-[11px] tabular-nums';
const ON = 'bg-secondary text-foreground';
/** A total's rule over its row, drawn inside the cells so the row keeps its height. */
const TOTAL_RULE = 'shadow-[inset_0_1px_0_hsl(var(--foreground)/0.4)]';
const OFF = 'bg-muted text-foreground';

interface RowActions {
  select: (at: GridPlace) => void;
  keyDown: (e: KeyboardEvent<HTMLButtonElement>, at: GridPlace) => void;
  /** A double click. */
  activate: (at: GridPlace) => void;
  editor: (at: GridPlace) => ReactNode;
}

interface Shared {
  actions: MutableRefObject<RowActions>;
  cells: MutableRefObject<Map<string, HTMLButtonElement>>;
}

const placeId = (r: number, c: number) => `${r}:${c}`;
/** A key that starts a figure: a digit, a point, a minus, an opening bracket. */
const TYPED_FIGURE = /^[\d.\-(]$/;
/** The letters before the first value column: the label's and the unit's. */
const FIRST_VALUE = ADDRESSING.firstPeriodColumn - ADDRESSING.labelColumn;
/** Columns A and B as places, when they are cells. */
const COL_A = -FIRST_VALUE;
const COL_B = COL_A + 1;

function RowNumber({ n, on, style, frozen = false }: { n: number; on: boolean; style?: CSSProperties; frozen?: boolean }) {
  return (
    <td aria-hidden="true" style={style} className={cn(CELL, NUMBER, STICK_NUM, frozen ? 'z-30' : 'z-10', on ? ON : OFF)}>
      {n}
    </td>
  );
}

/** A section band: the row's cells navy, its words white. */
const SECTION = 'bg-bp-navy text-white font-semibold';
/** The solid rule before the long-range plan's first column. */
const PLAN_RULE = 'border-l-2 border-l-bp-navy';
const DASHED_RULE = 'border-l-2 border-l-foreground/40 [border-left-style:dashed]';

const SheetRow = memo(function SheetRow({
  row,
  r,
  keys,
  columns,
  firstForecast,
  ruleAt,
  cell,
  labelCells,
  top,
  selectedCol,
  focusCol,
  editingCol,
  decorate,
  shared,
}: {
  row: GridRow;
  r: number;
  keys: (string | undefined)[];
  columns: GridColumn[];
  firstForecast: number;
  ruleAt: number;
  cell: GridModel['cell'];
  labelCells: boolean;
  /** A frozen header row's offset from the top of the grid. */
  top?: string;
  /** Undefined when the selection is on another row. */
  selectedCol?: number;
  focusCol?: number;
  editingCol?: number;
  decorate?: (key: string) => CellDecoration | null;
  shared: Shared;
}) {
  const is = (st: GridRowStyle) => !!row.styles?.includes(st);
  const total = is('total');
  const ratio = is('ratio');
  const bold = is('bold');
  const section = is('section');
  const frozen = top !== undefined;
  const stick: CSSProperties | undefined = frozen ? { top } : undefined;
  /** A frozen row's cells sit over the body's; its A and B over its own cells. */
  const zHead = frozen ? 'sticky z-20' : '';
  const zLabel = frozen ? 'z-30' : 'z-10';
  const labelButton = (c: number, text: string, className: string) => (
    <button
      ref={(el) => (el ? shared.cells.current.set(placeId(r, c), el) : shared.cells.current.delete(placeId(r, c)))}
      type="button"
      tabIndex={focusCol === c ? 0 : -1}
      onClick={() => shared.actions.current.select({ r, c })}
      onKeyDown={(e) => shared.actions.current.keyDown(e, { r, c })}
      aria-label={text}
      className={cn('flex w-full items-center px-2 text-left', ROW_H, FOCUS, className, selectedCol === c && 'ring-2 ring-inset ring-ring')}
    >
      <span className="block min-w-0 truncate">{text}</span>
    </button>
  );
  return (
    <tr className={cn((total || bold) && 'font-semibold', ratio && 'italic', is('muted') && 'text-muted-foreground')}>
      <RowNumber n={row.n} on={selectedCol !== undefined} style={stick} frozen={frozen} />
      <th
        scope="row"
        title={row.label}
        style={stick}
        className={cn(
          CELL,
          STICK_A,
          zLabel,
          'bg-card text-left font-normal text-foreground',
          labelCells ? 'p-0' : 'px-2',
          (total || bold) && 'font-semibold',
          total && TOTAL_RULE,
          is('muted') && 'text-muted-foreground',
          section && SECTION,
        )}
      >
        {labelCells ? labelButton(COL_A, row.label, cn(is('indent') && 'pl-5', ratio && 'italic')) : <span className="block truncate">{row.label}</span>}
      </th>
      <td
        title={row.unit}
        style={stick}
        className={cn(
          CELL,
          STICK_B,
          zLabel,
          frozen && 'sticky',
          'bg-card text-xs not-italic text-muted-foreground',
          labelCells ? 'p-0' : 'px-2',
          bold && 'font-normal',
          total && TOTAL_RULE,
          section && SECTION,
        )}
      >
        {labelCells ? labelButton(COL_B, row.unit, ratio ? 'italic' : '') : <span className="block whitespace-nowrap sm:truncate">{row.unit}</span>}
      </td>
      {columns.map((p, c) => {
        const key = keys[c];
        const view = cell(key, r, c);
        const selected = selectedCol === c;
        const deco = key ? decorate?.(key) ?? null : null;
        return (
          <td
            key={p.id}
            role="gridcell"
            aria-selected={selected}
            style={stick}
            className={cn(
              CELL,
              zHead,
              'p-0 text-right',
              p.fy && 'bg-muted',
              frozen && !p.fy && 'bg-card',
              c === firstForecast && DASHED_RULE,
              c === ruleAt && PLAN_RULE,
              total && TOTAL_RULE,
              section && SECTION,
            )}
          >
            {editingCol === c ? (
              shared.actions.current.editor({ r, c })
            ) : (
              <button
                ref={(el) => (el ? shared.cells.current.set(placeId(r, c), el) : shared.cells.current.delete(placeId(r, c)))}
                type="button"
                tabIndex={focusCol === c ? 0 : -1}
                onClick={() => shared.actions.current.select({ r, c })}
                onDoubleClick={() => shared.actions.current.activate({ r, c })}
                onKeyDown={(e) => shared.actions.current.keyDown(e, { r, c })}
                aria-label={`${row.label}, ${p.label}: ${view.text}, ${view.kind}${deco?.label ? `, ${deco.label}` : ''}`}
                className={cn('flex w-full flex-col items-end justify-center px-2', ROW_H, FOCUS, view.className, deco?.className, selected && 'ring-2 ring-inset ring-ring')}
              >
                <span className="whitespace-nowrap">
                  {deco?.glyph && (
                    <span aria-hidden="true" className="mr-1 text-[10px] not-italic text-foreground">
                      {deco.glyph}
                    </span>
                  )}
                  {view.text}
                </span>
                {deco?.note && <span className="whitespace-nowrap text-[10px] font-normal not-italic text-foreground">{deco.note}</span>}
              </button>
            )}
          </td>
        );
      })}
    </tr>
  );
});

const ChecksRowView = memo(function ChecksRowView({
  check,
  r,
  selectedCol,
  focusCol,
  shared,
}: {
  check: CheckRow;
  r: number;
  selectedCol: number;
  focusCol: number;
  shared: Shared;
}) {
  return (
    <tr>
      <RowNumber n={rowNumber(r)} on={selectedCol >= 0} />
      <th scope="row" title={check.label} className={cn(CELL, STICK_A, 'z-10 bg-card px-2 text-left font-normal text-foreground')}>
        <span className="block truncate">{check.label}</span>
      </th>
      <td title={check.unit} className={cn(CELL, STICK_B, 'z-10 bg-card px-2 text-xs text-muted-foreground')}>
        <span className="block whitespace-nowrap sm:truncate">{check.unit}</span>
      </td>
      {CHECK_COLUMNS.map((col, c) => {
        const cell = check.cells[c];
        const selected = selectedCol === c;
        const goes = col.id === 'cell';
        return (
          <td key={col.id} role="gridcell" aria-selected={selected} className={cn(CELL, 'p-0', cell.value !== undefined ? 'text-right' : 'text-left')}>
            <button
              ref={(el) => (el ? shared.cells.current.set(placeId(r, c), el) : shared.cells.current.delete(placeId(r, c)))}
              type="button"
              tabIndex={focusCol === c ? 0 : -1}
              onClick={() => (goes ? shared.actions.current.activate({ r, c }) : shared.actions.current.select({ r, c }))}
              onKeyDown={(e) => shared.actions.current.keyDown(e, { r, c })}
              aria-label={`${check.label}, ${col.label}: ${cell.text}${goes ? `, ${COPY.checksGoTo}` : ''}`}
              className={cn(
                'flex w-full items-center whitespace-nowrap px-2',
                cell.value !== undefined ? 'justify-end' : 'justify-start',
                ROW_H,
                FOCUS,
                goes && 'tabular-nums text-accent underline-offset-2 hover:underline',
                col.id === 'status' && check.status === 'differs' && 'font-semibold',
                selected && 'ring-2 ring-inset ring-ring',
              )}
            >
              {cell.text}
            </button>
          </td>
        );
      })}
    </tr>
  );
});

/**
 * A Finance in Action sheet as a GridModel: its rows from row 2, its periods
 * from column C, each cell in its kind's colours and the house format, the
 * selection the view's. `cell` keeps its identity until the values change,
 * so a move of the selection redraws two rows, not the sheet.
 */
function useViewModel(view: ModelView | undefined, sheetId: ViewSheetId): GridModel | null {
  const pkg = view?.pkg;
  const wb = view?.wb;
  const values = view?.values;
  const sheet = !pkg || sheetId === CHECKS_SHEET.id ? undefined : pkg.sheets.find((s) => s.id === sheetId) ?? pkg.sheets[0];
  const columns = useMemo<GridColumn[]>(() => (pkg ? pkg.periods.map((p) => ({ id: p.id, label: p.label, fy: p.kind === 'fy', forecast: p.forecast })) : []), [pkg]);
  const rows = useMemo<GridRow[]>(
    () => (sheet ? sheet.rows.map((row, r) => ({ id: row.id, n: rowNumber(r), label: row.label, unit: row.unit, styles: row.style ? [row.style] : undefined })) : []),
    [sheet],
  );
  /** Every cell's key, by row then period: worked once a sheet. */
  const keys = useMemo(
    () => (sheet && pkg && wb ? sheet.rows.map((row) => pkg.periods.map((p) => wb.keyOf(`${sheet.id}!${row.id}`, p.id)!)) : []),
    [sheet, pkg, wb],
  );
  const cell = useCallback(
    (key: string | undefined, r: number, c: number): GridCellView => {
      const row = sheet!.rows[r];
      const kind = byId(CELL_KINDS, row.cells[c].kind);
      const v = key ? values!.get(key) : undefined;
      return { text: formatForRow(isNum(v) ? v : null, row), className: kind?.className, kind: kind?.label ?? row.cells[c].kind };
    },
    [sheet, values],
  );
  const selectedKey = view?.selected;
  const selected = useMemo<GridPlace | null>(() => {
    const a = selectedKey && wb ? wb.address(selectedKey) : undefined;
    return a && sheet && a.sheet === sheet.id ? { r: a.rowIndex, c: a.periodIndex } : null;
  }, [selectedKey, wb, sheet]);
  const select = view?.select;
  return useMemo(() => {
    if (!sheet || !pkg || !wb || !select) return null;
    return {
      tabId: `fia-tab-${sheet.id}`,
      label: byId(SHEETS, sheet.id)?.label ?? sheet.id,
      corner: pkg.meta.ticker,
      unitHead: 'Unit',
      columns,
      rows,
      keys,
      cell,
      selected,
      select: (_at: GridPlace, key: string | undefined) => {
        if (key) select(key);
      },
      firstForecast: pkg.periods.findIndex((p) => p.forecast),
      openAt: wb.periodIndex(pkg.meta.asOf.latestQuarter),
    };
  }, [sheet, pkg, wb, select, columns, rows, keys, cell, selected]);
}

/** The offsets from the grid's top of its letters row and its frozen header rows, measured as drawn. */
function useFrozenTops(table: MutableRefObject<HTMLTableElement | null>, count: number, deps: readonly unknown[]): string[] {
  const fallback = useMemo(() => Array.from({ length: count }, (_, i) => `calc(var(--fia-letters-h) + ${i} * 1.75rem)`), [count]);
  const [tops, setTops] = useState<string[]>(fallback);
  useLayoutEffect(() => {
    const el = table.current;
    if (!count || !el) return;
    const measure = () => {
      const trs = Array.from(el.tHead?.rows ?? []);
      let y = 0;
      const next: string[] = [];
      trs.forEach((tr, i) => {
        if (i > 0) next.push(`${y}px`);
        y += tr.getBoundingClientRect().height;
      });
      // Before layout (a test's DOM has none), keep the estimate.
      if (y > 0 && next.length === count) setTops((prev) => (prev.join() === next.join() ? prev : next));
    };
    measure();
    if (typeof ResizeObserver === 'undefined') return;
    const ro = new ResizeObserver(measure);
    ro.observe(el);
    return () => ro.disconnect();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [count, ...deps]);
  return count ? tops : [];
}

export function ModelGrid({
  view,
  model: given,
  sheetId,
  decorate,
  editing,
  zoom = LIMITS.zoomDefault,
  reveal,
  checks,
  ariaLabel,
}: {
  /** A Finance in Action sheet: the view, and the sheet by `sheetId`. */
  view?: ModelView;
  /** Any other workbook's sheet, drawn as given. */
  model?: GridModel;
  sheetId?: ViewSheetId;
  decorate?: (key: string) => CellDecoration | null;
  editing?: GridEditing;
  /** Per cent. */
  zoom?: number;
  /** A place to bring into view and focus; a new object for each request. */
  reveal?: GridPlace | null;
  /** The Checks sheet, when it is the one shown. */
  checks?: GridChecks;
  /** The grid's accessible name, in place of "<sheet> sheet". */
  ariaLabel?: string;
}) {
  const onChecks = !given && sheetId === CHECKS_SHEET.id;
  const fromView = useViewModel(given ? undefined : view, (sheetId ?? '') as ViewSheetId);
  const model = given ?? fromView;
  const sheetLabel = onChecks ? CHECKS_SHEET.label : model!.label;
  const checkRows = useMemo(() => checks?.rows ?? [], [checks?.rows]);
  const columns = model?.columns ?? [];
  const rows = model?.rows ?? [];
  const keys = model?.keys ?? [];
  const labelCells = !onChecks && !!model?.labelCells;
  const headerRows = onChecks ? 0 : Math.min(model?.headerRows ?? 0, rows.length);
  const rowCount = onChecks ? checkRows.length : rows.length;
  const colCount = onChecks ? CHECK_COLUMNS.length : columns.length;
  const minCol = labelCells ? -FIRST_VALUE : 0;
  const firstForecast = model?.firstForecast ?? -1;
  const ruleAt = model?.ruleAt ?? -1;
  const markColumns = model?.markColumns ?? true;
  const heads = onChecks ? letters(checksHeader().length) : columnLetters(columns.length);

  // The selected place on this sheet: the model's selection, or on Checks the grid's own cursor.
  const selected: GridPlace | null = onChecks ? checks?.cursor ?? null : model?.selected ?? null;

  const [focus, setFocus] = useState<GridPlace>(() => (onChecks ? { r: 0, c: 0 } : model?.selected ?? { r: headerRows, c: 0 }));
  const [editingAt, setEditingAt] = useState<GridPlace | null>(null);
  const [typed, setTyped] = useState<string | undefined>(undefined);
  const cells = useRef(new Map<string, HTMLButtonElement>());
  const viewport = useRef<HTMLDivElement>(null);
  const table = useRef<HTMLTableElement | null>(null);
  const periodHeads = useRef(new Map<number, HTMLTableCellElement>());
  const tops = useFrozenTops(table, headerRows, [model?.tabId, zoom]);

  // The tab stop follows the selection, wherever it was made (a node, a bar, the name box).
  useEffect(() => {
    if (selected) setFocus(selected);
  }, [selected]);

  // D-S7: open with the latest reported quarter and the forecast in view, and a few quarters before them where
  // there is room; where there is not, the forecast comes before the earlier quarters, never before the latest.
  const latest = onChecks ? -1 : model?.openAt ?? -1;
  useLayoutEffect(() => {
    const el = viewport.current;
    const first = periodHeads.current.get(0);
    const from = periodHeads.current.get(Math.max(0, latest - LIMITS.openColumnsBefore));
    const last = periodHeads.current.get(latest);
    if (!el || !first || !from || !last) return;
    const end = el.scrollWidth - el.clientWidth;
    el.scrollLeft = Math.max(from.offsetLeft - first.offsetLeft, Math.min(end, last.offsetLeft - first.offsetLeft));
  }, [latest]);

  // An editor that closes takes its input away: the focus goes back to the cell, unless it went elsewhere.
  const refocus = useRef<GridPlace | null>(null);
  useEffect(() => {
    const at = refocus.current;
    if (editingAt || !at) return;
    refocus.current = null;
    if (!document.activeElement || document.activeElement === document.body) cells.current.get(placeId(at.r, at.c))?.focus();
  }, [editingAt]);

  // A jump (the name box, a check's cell): focus the place and scroll it into view.
  useEffect(() => {
    if (!reveal) return;
    setFocus(reveal);
    const el = cells.current.get(placeId(reveal.r, reveal.c));
    el?.focus({ preventScroll: true });
    if (el && typeof el.scrollIntoView === 'function') el.scrollIntoView({ block: 'nearest', inline: 'nearest' });
  }, [reveal]);

  const keyAt = (at: GridPlace): string | undefined => (onChecks ? checkRows[at.r]?.key : at.c < 0 ? undefined : keys[at.r]?.[at.c]);
  const clamp = (at: GridPlace): GridPlace => ({ r: Math.max(0, Math.min(rowCount - 1, at.r)), c: Math.max(minCol, Math.min(colCount - 1, at.c)) });
  const select = (at: GridPlace) => {
    setFocus(at);
    const key = keyAt(at);
    if (onChecks) {
      checks?.onCursor(at);
      // A check's row selects the checked cell, for the inspector.
      if (key) view?.select(key);
    } else model?.select(at, key);
  };
  const moveTo = (r: number, c: number) => {
    const at = clamp({ r, c });
    select(at);
    cells.current.get(placeId(at.r, at.c))?.focus();
  };
  const canEdit = (at: GridPlace) => {
    const key = keyAt(at);
    return !onChecks && !!key && !!editing?.canEdit(key);
  };
  const startEdit = (at: GridPlace, initial?: string) => {
    select(at);
    setTyped(initial);
    setEditingAt(at);
  };

  const actions = useRef<RowActions>(null as unknown as RowActions);
  actions.current = {
    select,
    activate: (at) => {
      if (onChecks) {
        const key = keyAt(at);
        if (key && CHECK_COLUMNS[at.c]?.id === 'cell') checks?.onOpen(key);
        else select(at);
      } else if (canEdit(at)) startEdit(at);
    },
    keyDown: (e, { r, c }) => {
      const moves: Record<string, [number, number]> = {
        ArrowRight: [r, c + 1],
        ArrowLeft: [r, c - 1],
        ArrowDown: [r + 1, c],
        ArrowUp: [r - 1, c],
        Home: [r, minCol],
        End: [r, colCount - 1],
      };
      const to = moves[e.key];
      if (to) {
        e.preventDefault();
        moveTo(to[0], to[1]);
        return;
      }
      if (onChecks || !editing) return;
      const figure = editing.typeToEdit && !e.ctrlKey && !e.metaKey && !e.altKey && TYPED_FIGURE.test(e.key);
      if (e.key !== 'Enter' && e.key !== 'F2' && !figure) return;
      if (canEdit({ r, c })) {
        e.preventDefault();
        startEdit({ r, c }, figure ? e.key : undefined);
      } else if (editing.refuse) {
        e.preventDefault();
        editing.refuse(keyAt({ r, c }));
      }
    },
    editor: (at) => {
      const key = keyAt(at);
      if (!key || !editing) return null;
      return editing.editor(
        key,
        (move) => {
          const to = move ? clamp({ r: at.r + move.dr, c: at.c + move.dc }) : at;
          refocus.current = to;
          if (move) select(to);
          setTyped(undefined);
          setEditingAt(null);
        },
        typed,
      );
    },
  };
  const shared = useMemo<Shared>(() => ({ actions, cells }), []);

  const style = { '--fia-grid-scale': String(zoom / PERCENT) } as CSSProperties;
  const headers = onChecks ? checksHeader() : null;
  const sheetRow = (row: GridRow, r: number, top?: string) => (
    <SheetRow
      key={row.id}
      row={row}
      r={r}
      keys={keys[r] ?? []}
      columns={columns}
      firstForecast={firstForecast}
      ruleAt={ruleAt}
      cell={model!.cell}
      labelCells={labelCells}
      top={top}
      selectedCol={selected?.r === r ? selected.c : undefined}
      focusCol={focus.r === r ? focus.c : undefined}
      editingCol={editingAt?.r === r && editing ? editingAt.c : undefined}
      decorate={decorate}
      shared={shared}
    />
  );

  return (
    <div
      id="fia-sheet"
      ref={viewport}
      role="tabpanel"
      aria-labelledby={onChecks ? `fia-tab-${CHECKS_SHEET.id}` : model!.tabId}
      style={style}
      data-fia-grid
      className={cn(
        'relative max-h-[min(70vh,44rem)] overflow-auto overscroll-x-contain border-b border-border bg-card',
        'group-data-[full-screen]:max-h-none group-data-[full-screen]:min-h-0 group-data-[full-screen]:flex-1',
        '[--fia-col-num:2.5rem] [--fia-letters-h:1rem]',
        model?.columnWidths ?? COLUMN_WIDTHS,
        '[scroll-padding-left:calc(var(--fia-col-num)+var(--fia-col-a))] [scroll-padding-top:3.5rem] sm:[scroll-padding-left:calc(var(--fia-col-num)+var(--fia-col-a)+var(--fia-col-b))]',
      )}
    >
      <table ref={table} role="grid" aria-label={ariaLabel ?? `${sheetLabel} sheet`} className="w-max min-w-full border-separate border-spacing-0 text-[length:calc(0.8125rem*var(--fia-grid-scale))] tabular-nums">
        <thead>
          <tr aria-hidden="true">
            <th className={cn(CELL, LETTER, STICK_NUM, 'top-0 z-30', OFF)} />
            {heads.map((l, i) => {
              const frozen = i < FIRST_VALUE;
              const on = selected !== null && i === selected.c + FIRST_VALUE;
              const period = onChecks ? undefined : columns[i - FIRST_VALUE];
              const c = i - FIRST_VALUE;
              return (
                <th
                  key={l}
                  className={cn(
                    CELL,
                    LETTER,
                    'sticky top-0',
                    i === 0 ? STICK_A : i === 1 ? STICK_B : '',
                    frozen ? 'z-30' : 'z-20',
                    on ? ON : OFF,
                    period && c === firstForecast && DASHED_RULE,
                    period && c === ruleAt && PLAN_RULE,
                  )}
                >
                  <span data-fia-letter>{l}</span>
                  {/* The forecast and the year say so over their column; the header row says it to a screen reader. */}
                  {markColumns && period?.forecast && <span className="font-sans text-[10px] uppercase tracking-wider"> forecast</span>}
                  {markColumns && period?.fy && <span className="font-sans text-[10px] uppercase tracking-wider"> year</span>}
                </th>
              );
            })}
          </tr>
          {headerRows > 0 ? (
            rows.slice(0, headerRows).map((row, r) => sheetRow(row, r, tops[r]))
          ) : (
            <tr>
              <td aria-hidden="true" className={cn(CELL, NUMBER, STICK_NUM, HEAD_TOP, 'z-30', OFF)}>
                {ADDRESSING.headerRow}
              </td>
              <th scope="col" className={cn(CELL, STICK_A, HEAD_TOP, 'z-30 bg-card px-2 py-1 text-left font-semibold text-foreground')}>
                {onChecks ? headers![0] : model!.corner}
              </th>
              <th scope="col" className={cn(CELL, STICK_B, HEAD_TOP, 'z-30 bg-card px-2 py-1 text-left font-medium text-muted-foreground')}>
                {onChecks ? headers![1] : model!.unitHead}
              </th>
              {onChecks
                ? CHECK_COLUMNS.map((col) => (
                    <th key={col.id} scope="col" className={cn(CELL, HEAD_TOP, 'z-20 min-w-[calc(6rem*var(--fia-grid-scale))] bg-card px-2 py-1 text-left font-semibold text-foreground')}>
                      {col.label}
                    </th>
                  ))
                : columns.map((p, i) => (
                    <th
                      key={p.id}
                      ref={(el) => (el ? periodHeads.current.set(i, el) : periodHeads.current.delete(i))}
                      scope="col"
                      className={cn(
                        CELL,
                        HEAD_TOP,
                        'z-20 min-w-[calc(5.5rem*var(--fia-grid-scale))] whitespace-nowrap bg-card px-2 py-1 text-right font-semibold text-foreground',
                        p.fy && 'bg-muted',
                        p.forecast && 'italic',
                        i === firstForecast && DASHED_RULE,
                        i === ruleAt && PLAN_RULE,
                      )}
                    >
                      {p.label}
                      {p.forecast && <span className="sr-only"> forecast</span>}
                      {p.fy && <span className="sr-only"> year</span>}
                    </th>
                  ))}
            </tr>
          )}
        </thead>
        <tbody>
          {onChecks
            ? checkRows.map((check, r) => (
                <ChecksRowView
                  key={check.key}
                  check={check}
                  r={r}
                  selectedCol={selected?.r === r ? selected.c : -1}
                  focusCol={focus.r === r ? focus.c : -1}
                  shared={shared}
                />
              ))
            : rows.slice(headerRows).map((row, i) => sheetRow(row, i + headerRows))}
        </tbody>
      </table>
      {onChecks && !checkRows.length && <p className="px-3 py-4 text-sm text-muted-foreground">{COPY.checksNone}</p>}
    </div>
  );
}
