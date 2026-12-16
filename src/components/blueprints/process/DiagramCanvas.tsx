/**
 * A drawio page drawn natively from its geometry (docs/prd/industry-blueprints/README.md §5: no
 * iframe, no diagrams.net viewer). Positions are the source's pixels, so the canvas scrolls
 * sideways inside its frame rather than scaling.
 *
 * Layers, bottom up, as the mockup stacks them: swimlanes, then the edges in one SVG, then every
 * other vertex, then whatever the caller overlays (badges, the swimlane's data rows).
 */
import { Fragment, useId, type CSSProperties, type ReactNode } from 'react';
import type { Diagram, Edge, Geom, Vertex } from '@/lib/blueprints/content';

export const at = (g: Geom): CSSProperties => ({ position: 'absolute', left: g.x, top: g.y, width: g.w, height: g.h });

/** A label's first line bold, the rest after a break: "PR-E2.1\nMencatat …". */
export function VertexLabel({ label }: { label: string }) {
  const [first, ...rest] = label.split('\n');
  return (
    <span>
      <b>{first}</b>
      {rest.map((l, i) => (
        <Fragment key={i}>
          <br />
          {l}
        </Fragment>
      ))}
    </span>
  );
}

function edgePath(e: Edge): string {
  return e.points.map((p, i) => `${i === 0 ? 'M' : 'L'} ${p.x} ${p.y}`).join(' ');
}

interface Props {
  diagram: Diagram;
  /** The canvas height when the caller draws rows below the diagram. */
  height?: number;
  /** Draws one vertex, positioned; null leaves it out. Lanes are drawn here, not by the caller. */
  renderVertex: (v: Vertex) => ReactNode;
  children?: ReactNode;
  className?: string;
  testId?: string;
}

export function DiagramCanvas({ diagram, height, renderVertex, children, className, testId }: Props) {
  const marker = `bp-arrow-${useId().replace(/[^a-zA-Z0-9_-]/g, '')}`;
  const lanes = diagram.vertices.filter((v) => v.kind === 'lane');
  const h = height ?? diagram.height;
  return (
    <div className={className} style={{ position: 'relative', width: diagram.width, height: h }} data-testid={testId}>
      {lanes.map((v, i) => (
        <div key={v.id} style={at(v.geom)} className={`box-border border-b border-border ${i % 2 ? 'bg-bp-lane-alt' : 'bg-card'}`} aria-hidden="true" />
      ))}
      <svg
        aria-hidden="true"
        width={diagram.width}
        height={h}
        className="pointer-events-none absolute left-0 top-0 overflow-visible text-muted-foreground"
        fill="none"
        stroke="currentColor"
        strokeWidth={2}
        strokeLinecap="round"
        strokeLinejoin="round"
      >
        <defs>
          <marker id={marker} orient="auto" markerWidth={5} markerHeight={5} refX={2} refY={2} overflow="visible">
            <path d="M0 0 L4 2 L0 4 Z" fill="currentColor" stroke="none" />
          </marker>
        </defs>
        {diagram.edges.map((e) => (
          <path key={e.id} d={edgePath(e)} strokeDasharray={e.dashed ? '6 6' : undefined} markerEnd={e.arrow ? `url(#${marker})` : undefined} />
        ))}
      </svg>
      {lanes.map((v) => (
        <div key={`${v.id}:label`} style={{ position: 'absolute', left: 12, top: v.geom.y + 12, width: 112 }} className="text-xs font-semibold leading-4 text-bp-ink">
          {v.label}
        </div>
      ))}
      {diagram.vertices
        .filter((v) => v.kind !== 'lane')
        .map((v) => (
          <Fragment key={v.id}>{renderVertex(v)}</Fragment>
        ))}
      {children}
    </div>
  );
}
