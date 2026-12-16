/**
 * The cycle map (mockup Detail.dc.html, "Peta siklus"): the blueprint's stages and the other cycles
 * they touch. A stage opens its flowchart; with the hidden-pairs overlay on, each stage carrying a
 * pair wears its badge on its top-right corner, as the mockup places it.
 */
import type { Blueprint, Vertex } from '@/lib/blueprints/content';
import { BP_COPY } from '@/lib/blueprints/copy';
import { cn } from '@/lib/utils';
import { DiagramCanvas, VertexLabel, at } from './DiagramCanvas';

const BADGE_W = 76;

interface Props {
  bp: Blueprint;
  stage: string;
  showPairs: boolean;
  onStage: (id: string) => void;
}

export function CycleMapView({ bp, stage, showPairs, onStage }: Props) {
  if (!bp.cycle) return null;
  const { diagram, note } = bp.cycle;
  const pairs = bp.hiddenPairs ?? [];
  const stageVertex = (id: string) => diagram.vertices.find((v) => v.kind === 'stage' && v.ref === id);
  const externals = diagram.vertices.filter((v) => v.kind === 'external').map((v) => v.label.split('\n')[0]);

  const renderVertex = (v: Vertex) => {
    if (v.kind === 'stage' && v.ref) {
      const on = v.ref === stage;
      return (
        <button
          type="button"
          style={at(v.geom)}
          aria-pressed={on}
          onClick={() => onStage(v.ref!)}
          data-testid={`bp-cycle-${v.ref}`}
          className={cn(
            'box-border flex items-center justify-center rounded-lg border px-2.5 py-1.5 text-center text-xs leading-[15px] focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-accent',
            on ? 'border-primary bg-primary text-primary-foreground' : 'border-bp-node-border bg-card text-foreground hover:border-accent',
          )}
        >
          <VertexLabel label={v.label} />
        </button>
      );
    }
    if (v.kind === 'external') {
      return (
        <div style={at(v.geom)} className="box-border flex items-center justify-center rounded-md bg-bp-external text-center text-xs leading-[15px] text-bp-ink">
          <VertexLabel label={v.label} />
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
    return null;
  };

  // Badges per stage, right to left from the stage's top-right corner when a stage has more than one.
  const badges = showPairs
    ? pairs.flatMap((p) => {
        const v = p.stage ? stageVertex(p.stage) : undefined;
        if (!v) return [];
        const nth = pairs.filter((q) => q.stage === p.stage).indexOf(p);
        return [{ id: p.id, left: v.geom.x + v.geom.w - 80 - nth * (BADGE_W + 4), top: v.geom.y - 12 }];
      })
    : [];

  return (
    <>
      <div className="mt-3 overflow-x-auto rounded-lg border border-border bg-card p-4">
        <DiagramCanvas diagram={diagram} renderVertex={renderVertex} testId="bp-cycle-map">
          {badges.map((b) => (
            <div
              key={b.id}
              style={{ position: 'absolute', left: b.left, top: b.top, width: BADGE_W, height: 20 }}
              className="box-border flex items-center justify-center rounded border border-bp-amber bg-fia-changed text-[11px] font-semibold text-bp-amber-badge"
              data-testid={`bp-pair-badge-${b.id}`}
            >
              {b.id}
            </div>
          ))}
        </DiagramCanvas>
      </div>
      <p className="mt-2 text-xs text-muted-foreground">
        {BP_COPY.cycleNote(externals)}
        {note ? ` ${note}` : ''}
      </p>
    </>
  );
}
