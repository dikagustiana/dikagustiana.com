/**
 * The Business plan tab (docs/prd/industry-blueprints/README.md §6; mockup DetailPlan.dc.html):
 * the KPI strip, then the workbook in the Finance in Action viewer's own card, formula bar, grid
 * and cell input, extended for a plan (ModelGrid's GridModel, the formula bar's detail line,
 * CellInput's spreadsheet keys), not forked.
 *
 * Every number is the Finance in Action formula engine's, over the plan's formulas with the
 * reader's edits in place (lib/blueprints/plan/model.ts). The edits live on the detail page, so
 * they survive a visit to another tab; nothing leaves the browser except as the downloaded .xlsx.
 *
 * Where the reader is: the sheet and the selected cell of each sheet. `sheet` and `cell` from the
 * URL (?tab=plan&sheet=as&cell=C17, as the Process tab's driver links write it) choose them and
 * bring the cell into view.
 */
import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { CellInput } from '@/components/finance-in-action/viewer/model/CellEditor';
import { WorkbookDownload } from '@/components/finance-in-action/viewer/model/WorkbookDownload';
import { FormulaBar } from '@/components/finance-in-action/viewer/model/FormulaBar';
import { ModelCard } from '@/components/finance-in-action/viewer/model/ModelCard';
import {
  ModelGrid,
  type CellDecoration,
  type GridCellView,
  type GridEditing,
  type GridModel,
  type GridPlace,
  type GridRow,
  type GridRowStyle,
} from '@/components/finance-in-action/viewer/model/ModelGrid';
import { SheetTabs } from '@/components/finance-in-action/viewer/model/SheetTabs';
import { cellKey, refsOf } from '@/lib/finance-in-action/engine';
import { parseTyped } from '@/lib/finance-in-action/view/sheetAddress';
import { stagePrefix, type Blueprint } from '@/lib/blueprints/content';
import { BP_COPY } from '@/lib/blueprints/copy';
import { HEADER_ROWS, type PlanCell, type PlanWorkbook } from '@/lib/blueprints/plan/build';
import { editText, parseEntry, show } from '@/lib/blueprints/plan/format';
import { checksOf, checksStatus, evaluatePlan, kpisOf, type PlanEdits } from '@/lib/blueprints/plan/model';
import type { RowDef } from '@/lib/blueprints/plan/types';
import { cn } from '@/lib/utils';

const C = BP_COPY.plan;
/** Columns A and B as the grid numbers them when they are cells. */
const COL_A = -2;
const COL_B = -1;
/** How many other-sheet inputs the formula bar offers as buttons. */
const JUMPS = 6;
/** The mockup's label and unit columns: A wide enough for the longest label, B for a unit (Rp jt, ekor, poin). */
const COLUMN_WIDTHS = '[--fia-col-a:10rem] [--fia-col-b:3.5rem] sm:[--fia-col-a:18rem] sm:[--fia-col-b:4.75rem]';
const TAB_PREFIX = 'bp-sheet-';

/** Column letter of a grid column: A, B, then the plan's period columns from C. */
const letterOf = (wb: PlanWorkbook, c: number): string => (c === COL_A ? 'A' : c === COL_B ? 'B' : wb.cols[c].L);

/** A typed or linked address's grid column: A → -2, B → -1, C… → 0…; undefined past the last column. */
function columnOf(wb: PlanWorkbook, col: number): number | undefined {
  const c = col - 3;
  if (c < COL_A || c >= wb.cols.length) return undefined;
  return c;
}

/** How a plan row is drawn. The first two header rows are bold, as the mockup's h1 and h2. */
function stylesOf(row: RowDef, r: number): GridRowStyle[] {
  const cls = (row.cls ?? '').split(/\s+/);
  const out: GridRowStyle[] = [];
  if (cls.includes('sec')) out.push('section');
  if (cls.includes('bold') || r < 2) out.push('bold');
  if (cls.includes('total')) out.push('total');
  if (cls.includes('ratio')) out.push('ratio', 'muted', 'indent');
  return out;
}

interface Props {
  wb: PlanWorkbook;
  bp: Blueprint | null;
  /** Sheet id from the URL. */
  sheet?: string;
  /** Cell address from the URL: C17. */
  cell?: string;
  edits: PlanEdits;
  setEdits: (next: PlanEdits) => void;
  /** Opens the Process tab at a step. */
  goStep: (stage: string, step?: string) => void;
}

export function PlanTab({ wb, bp, sheet: urlSheet, cell: urlCell, edits, setEdits, goStep }: Props) {
  const { def } = wb;
  const start = useMemo<GridPlace>(() => ({ r: def.start.row - 1, c: def.start.col - 2 }), [def]);
  const [sheetId, setSheetId] = useState(() => (urlSheet && wb.sheetById[urlSheet] ? urlSheet : def.start.sheet));
  const [sel, setSel] = useState<Record<string, GridPlace>>({});
  const [reveal, setReveal] = useState<GridPlace | null>(null);
  const [msg, setMsg] = useState('');
  /** An edit just committed: the move that follows keeps its "Dihitung ulang." */
  const keepMsg = useRef(false);

  const values = useMemo(() => evaluatePlan(wb, edits), [wb, edits]);
  const kpis = useMemo(() => kpisOf(wb, values), [wb, values]);
  const checks = useMemo(() => checksStatus(checksOf(wb, values)), [wb, values]);

  const sheet = wb.sheetById[sheetId] ?? wb.sheets[0];
  const name = sheet.def.name;
  const place = sel[sheet.def.id] ?? start;
  const key = place.c >= 0 ? cellKey(name, wb.cols[place.c].L, place.r + 1) : undefined;
  const selCell: PlanCell | undefined = key ? wb.cells.get(key) : undefined;

  // The URL names a sheet and a cell: open them, and bring the cell into view.
  useEffect(() => {
    if (!urlSheet || !wb.sheetById[urlSheet]) return;
    setSheetId(urlSheet);
    const typed = urlCell ? parseTyped(urlCell) : null;
    const c = typed ? columnOf(wb, typed.col) : undefined;
    const rows = wb.sheetById[urlSheet].def.rows.length;
    if (typed && c !== undefined && typed.row <= rows) {
      const at = { r: typed.row - 1, c };
      setSel((s) => ({ ...s, [urlSheet]: at }));
      setReveal({ ...at });
    }
  }, [urlSheet, urlCell, wb]);

  const goTo = useCallback(
    (s: string, at: GridPlace) => {
      setSheetId(s);
      setSel((prev) => ({ ...prev, [s]: at }));
      setReveal({ ...at });
      setMsg('');
    },
    [],
  );

  // The selected formula's inputs: on this sheet outlined, on others offered as buttons.
  const refs = useMemo(() => {
    if (!selCell || selCell.kind !== 'f') return { here: new Set<string>(), there: [] as string[] };
    const engineCell = wb.engineCells.get(selCell.key);
    const all = engineCell && engineCell.kind === 'formula' ? refsOf(engineCell.ast) : [];
    const own = `${name.toLowerCase()}!`;
    return {
      here: new Set(all.filter((k) => k.startsWith(own))),
      there: Array.from(new Set(all.filter((k) => !k.startsWith(own)))).slice(0, JUMPS),
    };
  }, [selCell, wb, name]);

  const rows = useMemo<GridRow[]>(
    () => sheet.def.rows.map((row, i) => ({ id: row.k, n: i + 1, label: row.label ?? '', unit: row.unit ?? '', styles: stylesOf(row, i) })),
    [sheet],
  );
  const keys = useMemo(
    () =>
      sheet.def.rows.map((_, i) =>
        wb.cols.map((col) => {
          const k = cellKey(name, col.L, i + 1);
          return wb.cells.has(k) ? k : undefined;
        }),
      ),
    [sheet, wb, name],
  );
  const cell = useCallback(
    (k: string | undefined, r: number): GridCellView => {
      const pc = k ? wb.cells.get(k) : undefined;
      if (!pc) return { text: '', kind: C.cellKind.none };
      const text = show(values.get(pc.key), pc.fmt);
      if (pc.kind === 'as') {
        const edited = pc.key in edits && edits[pc.key] !== pc.def;
        return {
          text,
          kind: edited ? C.cellKind.asEdited : C.cellKind.as,
          className: cn('cursor-text bg-fia-assumption-bg font-medium text-fia-assumption-fg', edited && 'shadow-[inset_0_-2px_0_hsl(var(--fia-assumption-fg))]'),
        };
      }
      if (pc.kind === 'h') {
        // The period row (2) is dark over the budget year; the tag, end-date and days rows are quiet.
        const dark = r === 1 && pc.col.fy;
        return { text, kind: C.cellKind.h, className: dark ? 'bg-primary text-primary-foreground' : r === 1 ? undefined : 'font-normal text-muted-foreground' };
      }
      // A button does not inherit the row's italics, so a ratio row's figures carry their own (the mockup's .ratio).
      return { text, kind: pc.kind === 'f' ? C.cellKind.f : C.cellKind.t, className: pc.row.cls?.includes('ratio') ? 'italic' : undefined };
    },
    [wb, values, edits],
  );

  const sheetDefId = sheet.def.id;
  const model = useMemo<GridModel>(
    () => ({
      tabId: `${TAB_PREFIX}${sheetDefId}`,
      label: name,
      corner: '',
      unitHead: '',
      columns: wb.cols.map((col) => ({ id: col.L, label: col.label, fy: !!col.fy })),
      rows,
      keys,
      cell,
      selected: place,
      select: (at) => {
        setSel((prev) => ({ ...prev, [sheetDefId]: at }));
        if (keepMsg.current) keepMsg.current = false;
        else setMsg('');
      },
      firstForecast: -1,
      ruleAt: wb.cols.findIndex((col) => col.first),
      openAt: -1,
      markColumns: false,
      headerRows: HEADER_ROWS,
      labelCells: true,
      columnWidths: COLUMN_WIDTHS,
    }),
    [sheetDefId, name, wb, rows, keys, cell, place],
  );

  const decorate = useCallback(
    (k: string): CellDecoration | null => (refs.here.has(k) ? { className: 'outline-dashed outline-[1.5px] -outline-offset-[3px] outline-bp-precedent', label: C.precedent } : null),
    [refs],
  );

  const commit = useCallback(
    (k: string, v: number) => {
      setEdits({ ...edits, [k]: v });
      setMsg(C.recalculated);
    },
    [edits, setEdits],
  );

  const editing = useMemo<GridEditing>(
    () => ({
      canEdit: (k) => wb.cells.get(k)?.kind === 'as',
      typeToEdit: true,
      refuse: () => setMsg(sheetDefId === def.assumptionsSheet ? C.onlyGreen : C.assumptionsElsewhere),
      editor: (k, close, initial) => {
        const pc = wb.cells.get(k)!;
        const v = k in edits ? edits[k] : pc.def ?? 0;
        return (
          <CellInput
            label={`${C.editLabel}: ${pc.row.label ?? ''}, ${pc.col.label}`}
            start={initial ?? editText(v, pc.fmt)}
            typed={initial !== undefined}
            parse={(text) => {
              const n = parseEntry(text, pc.fmt);
              return Number.isFinite(n) ? n : null;
            }}
            onCommit={(n, move) => {
              commit(k, n);
              keepMsg.current = !!move;
              close(move);
            }}
            onCancel={() => {
              setMsg('');
              close();
            }}
            errorText={C.badEntry}
            moves
            commitOnBlur
          />
        );
      },
    }),
    [wb, edits, commit, sheetDefId, def.assumptionsSheet],
  );

  const reset = () => {
    const n = Object.keys(edits).length;
    setEdits({});
    setMsg(n ? C.resetDone(n) : C.atDefault);
  };

  // The formula bar: the address, what the cell holds, and on its second line what it is.
  const address = `${letterOf(wb, place.c)}${place.r + 1}`;
  const row = sheet.def.rows[place.r];
  const bar = formulaBarOf();
  function formulaBarOf(): { text: string; kind: string; meta: string } {
    if (place.c < 0) return { text: place.c === COL_A ? row?.label ?? '' : row?.unit ?? '', kind: '', meta: place.c === COL_A ? C.labelMeta : C.unitMeta };
    if (!selCell) return { text: '', kind: '', meta: /sec|blank/.test(row?.cls ?? '') ? '' : C.emptyMeta };
    const v = values.get(selCell.key);
    if (selCell.kind === 'f') {
      const where = `${row?.label ? `${row.label}, ` : ''}${selCell.col.label}`;
      return { text: `=${selCell.f}`, kind: C.kindFormula, meta: C.formulaMeta(where, show(v, selCell.fmt), refs.here.size > 0) };
    }
    if (selCell.kind === 'as') {
      const changed = selCell.key in edits && edits[selCell.key] !== selCell.def;
      return {
        text: show(v, selCell.fmt),
        kind: changed ? C.kindEdited : C.kindAssumption,
        meta: C.assumptionMeta(changed ? show(selCell.def ?? null, selCell.fmt) : null, selCell.basis ?? ''),
      };
    }
    if (selCell.kind === 't') return { text: String(selCell.v ?? ''), kind: '', meta: C.textMeta };
    return { text: String(selCell.v ?? ''), kind: '', meta: C.headerMeta };
  }

  // Where an operating driver is measured: its step in the Process tab.
  const link = selCell?.kind === 'as' && selCell.link ? selCell.link : null;
  const linkStep = link ? bp?.stages.find((s) => s.id === link[0])?.steps.find((s) => s.n === link[1]) : undefined;
  const measured = link && linkStep ? C.measuredAt(`${stagePrefix(def.code)}-${link[0]}.${link[1]}`, linkStep.action) : null;

  const jumps = refs.there.map((k) => {
    const i = k.lastIndexOf('!');
    const target = wb.sheetByKeyName[k.slice(0, i)];
    const addr = k.slice(i + 1);
    return { k, sheet: target, addr };
  });

  const onGo = (typed: string): string | null => {
    const t = parseTyped(typed);
    const target = t ? (t.sheet === undefined ? sheet : wb.sheetByKeyName[t.sheet.toLowerCase()] ?? wb.sheets.find((s) => s.def.id === t.sheet)) : undefined;
    const c = t ? columnOf(wb, t.col) : undefined;
    if (!t || !target || c === undefined || t.row > target.def.rows.length) return C.noAddress(typed.trim());
    goTo(target.def.id, { r: t.row - 1, c });
    return null;
  };

  const firstPlan = wb.cols.find((col) => col.first)?.label ?? '';

  return (
    <div className="mt-6">
      <dl aria-label={C.kpisLabel} aria-live="polite" className="grid grid-cols-[repeat(auto-fill,minmax(180px,1fr))] gap-px overflow-hidden rounded-[10px] border border-border bg-border" data-testid="bp-kpis">
        {kpis.map((k) => (
          <div key={k.label} className="min-w-0 bg-card px-4 pb-3.5 pt-3">
            <dt className="text-[13px] text-muted-foreground">{k.label}</dt>
            <dd className="mt-1 truncate text-[22px] font-semibold leading-tight tabular-nums text-foreground" data-testid="bp-kpi-value">
              {k.value}
            </dd>
            <dd className="mt-0.5 text-[12.5px] text-muted-foreground">{k.sub}</dd>
          </div>
        ))}
      </dl>

      <div className="mt-5">
        <ModelCard
          id="bp-plan"
          labels={{ title: C.workbook, titleHidden: true, reset: C.reset, fullScreen: C.fullScreen, exitFullScreen: C.exitFullScreen }}
          legend={
            <ul aria-label={C.legendLabel} className="flex flex-wrap items-center gap-x-4 gap-y-1.5 py-2 text-[13px] text-muted-foreground">
              <li className="inline-flex items-center gap-1.5">
                <span aria-hidden="true" className="rounded border border-border px-1.5 text-[12.5px] tabular-nums text-foreground">
                  {C.legendFormulaSample}
                </span>
                {C.legendFormula}
              </li>
              <li className="inline-flex items-center gap-1.5">
                <span aria-hidden="true" className="rounded bg-fia-assumption-bg px-1.5 text-[12.5px] font-medium tabular-nums text-fia-assumption-fg">
                  {C.legendAssumptionSample}
                </span>
                {C.legendAssumption}
              </li>
            </ul>
          }
          status={
            <p role="status" className="text-[13px] text-muted-foreground" data-testid="bp-plan-status">
              {msg || (
                <span className={checks.ok ? undefined : 'font-semibold text-bp-negative'} data-testid="bp-checks">
                  {checks.text}
                </span>
              )}
            </p>
          }
          onReset={reset}
          download={
            <WorkbookDownload
              labels={{ idle: C.download, busy: C.downloading, failed: C.downloadFailed }}
              build={async () => {
                const { downloadPlanWorkbook } = await import('@/lib/blueprints/plan/export/xlsx');
                await downloadPlanWorkbook(wb, values, edits, bp ? `${def.code} ${bp.nameId}: ${C.title}` : `${def.code} ${C.title}`);
              }}
            />
          }
          tabs={
            <div className="flex flex-wrap items-end gap-x-3 gap-y-1 border-t border-border px-1 pt-1">
              <SheetTabs
                tabs={wb.sheets.map((s) => ({ id: s.def.id, label: s.def.name }))}
                current={sheet.def.id}
                onSheet={(id) => {
                  setSheetId(id);
                  setReveal(null);
                  setMsg('');
                }}
                idPrefix={TAB_PREFIX}
                label={C.sheetsLabel}
              />
              <p className="min-w-0 flex-[1_1_320px] px-0.5 pb-2 text-[12.5px] text-muted-foreground" data-testid="bp-sheet-note">
                {sheet.def.note}
              </p>
            </div>
          }
          formulaBar={
            <FormulaBar
              address={address}
              onGo={onGo}
              text={bar.text}
              detail={
                <>
                  {bar.kind && <b className="text-foreground">{bar.kind}</b>}
                  <span data-testid="bp-formula-meta">{bar.meta}</span>
                  {jumps.map((j) =>
                    j.sheet ? (
                      <button
                        key={j.k}
                        type="button"
                        aria-label={C.jumpLabel(j.sheet.def.name, j.addr)}
                        onClick={() => {
                          const t = parseTyped(j.addr);
                          const c = t ? columnOf(wb, t.col) : undefined;
                          if (t && c !== undefined) goTo(j.sheet!.def.id, { r: t.row - 1, c });
                        }}
                        className="min-h-6 rounded-md border border-input bg-secondary px-2 text-[12.5px] text-foreground hover:border-primary focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
                      >
                        {j.sheet.def.name} {j.addr}
                      </button>
                    ) : null,
                  )}
                  {measured && link && (
                    <button
                      type="button"
                      onClick={() => goStep(link[0], `${link[0]}.${link[1]}`)}
                      className="font-semibold text-accent underline underline-offset-2 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
                      data-testid="bp-measured-at"
                    >
                      {measured}
                    </button>
                  )}
                </>
              }
            />
          }
          note={<p className="max-w-[96ch] text-[13px] text-muted-foreground">{C.footer(firstPlan)}</p>}
        >
          <ModelGrid key={sheet.def.id} model={model} editing={editing} decorate={decorate} reveal={reveal} ariaLabel={C.gridLabel} />
        </ModelCard>
      </div>
    </div>
  );
}
