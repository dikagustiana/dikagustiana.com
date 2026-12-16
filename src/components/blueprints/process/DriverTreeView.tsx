/**
 * The driver tree (mockup Detail.dc.html, "Pohon driver"): the root dark, every node whose steps
 * include the open stage amber. A node the plan links to an assumption row is a button that opens
 * that row's cell in the Business plan; the others are plain boxes.
 */
import { Fragment } from 'react';
import type { Blueprint, TreeNode, Vertex } from '@/lib/blueprints/content';
import { BP_COPY } from '@/lib/blueprints/copy';
import { cn } from '@/lib/utils';
import { DiagramCanvas, at } from './DiagramCanvas';

interface Props {
  bp: Blueprint;
  stage: string;
  /** The tree node key (after "tree:") → a handler that opens its assumption, when the plan has one. */
  openLeaf: (nodeKey: string) => (() => void) | null;
}

/** True when one of the node's steps (E3.1, not R2C) belongs to the stage. */
export const nodeInStage = (n: TreeNode, stage: string) => n.steps.some((s) => /^E\d+\./.test(s) && s.split('.')[0] === stage);

function NodeText({ label, root }: { label: string; root: boolean }) {
  const lines = label.split('\n');
  return (
    <span>
      {lines.map((l, i) => (
        <Fragment key={i}>
          {i > 0 && <br />}
          {i === 0 ? <b>{l}</b> : i === lines.length - 1 && lines.length > 2 ? <span className={root ? 'text-primary-foreground/75' : 'text-muted-foreground'}>{l}</span> : l}
        </Fragment>
      ))}
    </span>
  );
}

export function DriverTreeView({ bp, stage, openLeaf }: Props) {
  const tree = bp.driverTree;
  if (!tree) return null;
  const nodeOf = new Map(tree.nodes.map((n) => [n.vertexId, n]));

  const renderVertex = (v: Vertex) => {
    if (v.kind === 'text') {
      return (
        <div style={{ position: 'absolute', left: v.geom.x, top: v.geom.y, width: v.geom.w }} className="text-center text-xs leading-4 text-muted-foreground">
          {v.label}
        </div>
      );
    }
    const n = nodeOf.get(v.id);
    if (!n) return null;
    const key = v.id.replace(/^tree:/, '');
    const on = !n.root && nodeInStage(n, stage);
    const cls = cn(
      'box-border flex items-center rounded-lg px-2.5 py-1.5 text-left text-xs leading-[15px]',
      n.root ? 'border border-primary bg-primary text-primary-foreground' : on ? 'border-2 border-bp-amber bg-fia-changed text-foreground' : 'border border-bp-node-border bg-card text-foreground',
    );
    const open = n.root ? null : openLeaf(key);
    if (open) {
      return (
        <button
          type="button"
          style={at(v.geom)}
          onClick={open}
          className={cn(cls, 'hover:border-accent focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-accent')}
          data-testid={`bp-tree-${key}`}
          data-on={on || undefined}
        >
          <NodeText label={v.label} root={n.root} />
        </button>
      );
    }
    return (
      <div style={at(v.geom)} className={cls} data-testid={`bp-tree-${key}`} data-on={on || undefined}>
        <NodeText label={v.label} root={n.root} />
      </div>
    );
  };

  return (
    <section className="mt-8" aria-labelledby="bp-tree-title">
      <div className="flex flex-wrap items-baseline justify-between gap-3">
        <h2 id="bp-tree-title" className="font-sans text-lg font-bold">
          {BP_COPY.treeTitle}
        </h2>
        <span className="text-xs text-muted-foreground">{BP_COPY.treeHint}</span>
      </div>
      <div className="mt-3 overflow-x-auto rounded-lg border border-border bg-card p-4">
        <DiagramCanvas diagram={tree.diagram} renderVertex={renderVertex} testId="bp-tree" />
      </div>
      {tree.note && <p className="mt-2 text-xs leading-normal text-muted-foreground">{tree.note}</p>}
    </section>
  );
}
