/**
 * The Value creation process tab (docs/prd/industry-blueprints/README.md §5; mockup Detail.dc.html):
 * the cycle map, the open stage's swimlane flowchart, its hidden pair and the drivers born there,
 * then the driver tree and the FSLI map. The three overlays start on.
 *
 * Which stage is open and which step is highlighted live in the URL (stage=E2&step=E2.1), so a
 * link from the Business plan's "Diukur di" lands on the step and the back button returns.
 */
import { useState } from 'react';
import type { Blueprint } from '@/lib/blueprints/content';
import { stagePrefix } from '@/lib/blueprints/content';
import { BP_COPY } from '@/lib/blueprints/copy';
import { assumptionLabel, type PlanWorkbook } from '@/lib/blueprints/plan/build';
import { cn } from '@/lib/utils';
import { CycleMapView } from './CycleMapView';
import { DriverTreeView } from './DriverTreeView';
import { FsliMapView } from './FsliMapView';
import { StageFlowView } from './StageFlowView';

interface Props {
  bp: Blueprint;
  /** The business plan, when the blueprint has one: driver buttons and tree leaves open its cells. */
  plan: PlanWorkbook | null;
  stage: string | undefined;
  step: string | undefined;
  /** Opens a stage, and a step in it. */
  goStage: (stage: string, step?: string) => void;
  /** Opens an assumption row's cell in the Business plan. */
  goDriver: (rowKey: string) => void;
}

/** The open stage: the one named, else the step's, else the first. */
export function openStage(bp: Blueprint, stage: string | undefined, step: string | undefined): string | null {
  const ids = bp.stages.map((s) => s.id);
  if (stage && ids.includes(stage)) return stage;
  const fromStep = step?.split('.')[0];
  if (fromStep && ids.includes(fromStep)) return fromStep;
  return ids[0] ?? null;
}

function Toggle({ on, onClick, children }: { on: boolean; onClick: () => void; children: string }) {
  return (
    <button
      type="button"
      aria-pressed={on}
      onClick={onClick}
      className={cn('min-h-9 rounded-full border px-3 text-xs font-semibold', on ? 'border-accent bg-muted text-accent' : 'border-border bg-card text-muted-foreground')}
    >
      {children}
    </button>
  );
}

export function ProcessTab({ bp, plan, stage, step, goStage, goDriver }: Props) {
  const [showPairs, setShowPairs] = useState(true);
  const [showTree, setShowTree] = useState(true);
  const [showFsli, setShowFsli] = useState(true);

  const open = openStage(bp, stage, step);
  const st = bp.stages.find((s) => s.id === open);
  if (!st) return <p className="mt-6 text-sm text-muted-foreground">{BP_COPY.noProcess}</p>;

  const highlight = step && step.split('.')[0] === st.id ? step : null;
  const pairs = (bp.hiddenPairs ?? []).filter((p) => p.stage === st.id);
  const feeds = plan
    ? (plan.def.feeds[st.id] ?? []).map((k) => ({ k, label: assumptionLabel(plan, k) })).filter((f): f is { k: string; label: string } => !!f.label)
    : [];
  const prefix = stagePrefix(bp.code);

  return (
    <div data-testid="bp-process">
      <div className="mt-6 flex flex-wrap items-center justify-between gap-3">
        <h2 className="font-sans text-lg font-bold">{BP_COPY.cycleMap}</h2>
        <div className="flex flex-wrap gap-1.5">
          <Toggle on={showPairs} onClick={() => setShowPairs((v) => !v)}>
            {BP_COPY.overlays.pairs}
          </Toggle>
          <Toggle on={showTree} onClick={() => setShowTree((v) => !v)}>
            {BP_COPY.overlays.tree}
          </Toggle>
          <Toggle on={showFsli} onClick={() => setShowFsli((v) => !v)}>
            {BP_COPY.overlays.fsli}
          </Toggle>
        </div>
      </div>

      <CycleMapView bp={bp} stage={st.id} showPairs={showPairs} onStage={(id) => goStage(id)} />

      <div className="mt-7">
        <h2 className="font-sans text-[22px] font-bold" data-testid="bp-stage-title">
          {st.ref} {st.name}
        </h2>
        {st.goal && <p className="mb-3 mt-1.5 text-sm text-muted-foreground">{st.goal}</p>}
      </div>

      <StageFlowView stage={st} highlight={highlight} showFsli={showFsli} showUe={showTree} />

      {showPairs && (
        <div className="mt-4 rounded-lg border border-bp-amber bg-bp-amber-wash px-4 py-3.5 text-[13px] leading-relaxed" data-testid="bp-pair-card">
          {pairs.length ? (
            <>
              <b>{BP_COPY.pairLead}</b>{' '}
              {pairs.map((p, i) => (
                <span key={p.id}>
                  {i > 0 && ' '}
                  {p.id} · {p.type}. A: {p.a}. B: {p.b}. {p.lossRule}
                </span>
              ))}
            </>
          ) : (
            <>
              <b>{BP_COPY.pairLead}</b> {BP_COPY.noPair}
            </>
          )}
        </div>
      )}

      {showTree && feeds.length > 0 && (
        <div className="mt-3 flex flex-wrap items-center gap-2 text-[13px]" data-testid="bp-feeds">
          <span className="text-muted-foreground">{BP_COPY.feedsLead}</span>
          {feeds.map((f) => (
            <button key={f.k} type="button" onClick={() => goDriver(f.k)} className="min-h-11 rounded-lg border border-border bg-card px-3.5 text-left font-medium hover:bg-muted">
              {BP_COPY.toPlan(f.label)}
            </button>
          ))}
        </div>
      )}

      {showTree && (
        <DriverTreeView
          bp={bp}
          stage={st.id}
          openLeaf={(key) => {
            const row = plan?.def.treeLinks[key];
            return row && assumptionLabel(plan!, row) ? () => goDriver(row) : null;
          }}
        />
      )}

      {showFsli && (
        <FsliMapView
          bp={bp}
          stage={st.id}
          prefix={prefix}
          onStep={(ref) => goStage(ref.split('.')[0], ref)}
        />
      )}
    </div>
  );
}
