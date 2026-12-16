/**
 * One stage's swimlane flowchart (mockup Detail.dc.html), drawn from its geometry, with the three
 * rows under it at each step's x: Data lahir always, FSLI with the FSLI overlay, Rumus UE with the
 * driver-tree overlay. No Dokumen row (README §5).
 *
 * The step the URL names (step=E2.1) is filled amber with a navy border and scrolled into view.
 * A stage the build could not draw (diagram null, logged in _build-report.md) falls back to a plain
 * list of its steps with the same rows.
 */
import { useEffect, useRef } from 'react';
import type { Stage, Step, Vertex } from '@/lib/blueprints/content';
import { BP_COPY } from '@/lib/blueprints/copy';
import { cn } from '@/lib/utils';
import { DiagramCanvas, VertexLabel, at } from './DiagramCanvas';

const ROW_H = 64;
const ROWS_GAP = 8;

interface Props {
  stage: Stage;
  /** E2.1, or null. */
  highlight: string | null;
  showFsli: boolean;
  showUe: boolean;
}

type RowKey = 'data' | 'fsli' | 'ue';
const ROW_TEXT: Record<RowKey, (s: Step) => string | null> = { data: (s) => s.dataBorn, fsli: (s) => s.fsli, ue: (s) => s.ueFormula };
const ROW_TONE: Record<RowKey, string> = { data: 'text-muted-foreground', fsli: 'text-fia-sourced', ue: 'text-fia-assumption-fg' };

export function StageFlowView({ stage, highlight, showFsli, showUe }: Props) {
  const frame = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!highlight) return;
    const el = frame.current?.querySelector<HTMLElement>(`[data-step="${highlight.replace(/["\\]/g, "")}"]`);
    if (el && typeof el.scrollIntoView === 'function') el.scrollIntoView({ block: 'center', inline: 'center' });
  }, [highlight, stage.id]);

  const rows: { key: RowKey; shown: boolean }[] = [
    { key: 'data', shown: true },
    { key: 'fsli', shown: showFsli },
    { key: 'ue', shown: showUe },
  ];

  if (!stage.diagram) {
    return (
      <div ref={frame} className="overflow-x-auto rounded-lg border border-border bg-card" data-testid="bp-stage-fallback">
        <p className="border-b border-border px-3 py-2 text-[13px] text-muted-foreground">{BP_COPY.stageFallback}</p>
        <ol className="min-w-[640px]">
          {stage.steps.map((s) => (
            <li
              key={s.ref}
              data-step={s.ref}
              className={cn(
                'grid grid-cols-[44px_170px_minmax(0,1fr)] gap-3 border-b border-border px-3 py-3.5 text-[13px]',
                highlight === s.ref && 'bg-fia-changed shadow-[inset_3px_0_0_hsl(var(--accent))]',
              )}
            >
              <span className="font-mono text-xs">{s.ref}</span>
              <span className="font-semibold">{s.role}</span>
              <span>
                {s.action}
                {rows
                  .filter((r) => r.shown)
                  .map((r) => (
                    <span key={r.key} className="mt-1 block text-xs">
                      <span className={cn('font-semibold uppercase tracking-wide', ROW_TONE[r.key])}>{BP_COPY.rows[r.key]}</span> {ROW_TEXT[r.key](s) || '—'}
                    </span>
                  ))}
              </span>
            </li>
          ))}
        </ol>
      </div>
    );
  }

  const { diagram } = stage;
  const top = diagram.height + ROWS_GAP;
  const height = top + rows.length * ROW_H;
  const vertexOf = new Map(diagram.vertices.map((v) => [v.id, v]));
  const placed = stage.steps.map((s) => ({ step: s, v: s.vertexId ? vertexOf.get(s.vertexId) : undefined })).filter((x): x is { step: Step; v: Vertex } => !!x.v);

  const renderVertex = (v: Vertex) => {
    if (v.kind === 'step' || v.kind === 'node') {
      const on = !!v.ref && v.ref === highlight;
      return (
        <div
          style={at(v.geom)}
          data-step={v.ref}
          data-highlighted={on || undefined}
          className={cn(
            'box-border flex items-center rounded-lg px-2.5 py-2 text-xs leading-[15px] text-foreground',
            on ? 'border-2 border-accent bg-fia-changed' : 'border border-bp-node-border bg-card',
          )}
        >
          <VertexLabel label={v.label} />
        </div>
      );
    }
    if (v.kind === 'decision') {
      return (
        <div
          style={{ ...at(v.geom), clipPath: 'polygon(50% 0, 100% 50%, 50% 100%, 0 50%)' }}
          className="box-border flex items-center justify-center bg-bp-amber-soft px-[30px] py-4 text-center text-[11px] leading-[14px] text-bp-amber-ink"
        >
          {v.label}
        </div>
      );
    }
    if (v.kind === 'text') {
      return (
        <div style={{ position: 'absolute', left: v.geom.x, top: v.geom.y, width: v.geom.w }} className="text-center text-xs leading-4 text-muted-foreground">
          {v.label}
        </div>
      );
    }
    if (v.kind === 'external') {
      return (
        <div style={at(v.geom)} className="box-border flex items-center justify-center rounded-md bg-bp-external text-center text-xs leading-[15px] text-bp-ink">
          <VertexLabel label={v.label} />
        </div>
      );
    }
    return null;
  };

  return (
    <div ref={frame} className="overflow-x-auto rounded-lg border border-border bg-card">
      <DiagramCanvas diagram={diagram} height={height} renderVertex={renderVertex} testId={`bp-stage-${stage.id}`}>
        {rows.map((r, i) => {
          const y = top + i * ROW_H;
          return (
            <div key={r.key}>
              <div style={{ position: 'absolute', left: 0, top: y, width: diagram.width, height: ROW_H }} className="box-border border-b border-border/60 bg-muted/30" aria-hidden="true" />
              {r.shown && (
                <>
                  <div style={{ position: 'absolute', left: 12, top: y + 8, width: 112 }} className={cn('text-[11px] font-semibold uppercase tracking-[.04em]', ROW_TONE[r.key])}>
                    {BP_COPY.rows[r.key]}
                  </div>
                  {placed.map(({ step, v }) => (
                    <div
                      key={step.ref}
                      style={{ position: 'absolute', left: v.geom.x, top: y + 8, width: v.geom.w, height: 48 }}
                      className="overflow-hidden text-xs leading-[15px] text-bp-ink"
                      data-row={`${r.key}:${step.ref}`}
                    >
                      {ROW_TEXT[r.key](step) || '—'}
                    </div>
                  ))}
                </>
              )}
            </div>
          );
        })}
      </DiagramCanvas>
    </div>
  );
}
