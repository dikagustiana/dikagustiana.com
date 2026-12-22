/**
 * The FSLI map and the reconciliation of the unit-economics model to the statements (mockup
 * Detail.dc.html, "Peta FSLI"). A row shaped by the open stage is washed amber; its step chips open
 * their step, the open stage's chips amber, and a cycle (R2C) that is not a step is a grey label.
 */
import type { Blueprint } from '@/lib/blueprints/content';
import { BP_COPY } from '@/lib/blueprints/copy';
import { cn } from '@/lib/utils';

const STEP = /^E\d+\.\d+$/;
const FR = 'grid grid-cols-[minmax(200px,1.6fr)_56px_minmax(170px,1.2fr)_minmax(170px,1.3fr)_minmax(130px,1fr)] items-start gap-3 border-b border-border px-3.5 py-2.5 text-[13px] leading-[1.45]';
const CR = 'grid grid-cols-[minmax(200px,1.2fr)_minmax(200px,1.4fr)_minmax(200px,1.4fr)_120px] gap-3 border-b border-border px-3.5 py-2.5 text-[13px] leading-[1.45]';
const HEAD = 'bg-muted/60 text-xs font-semibold text-muted-foreground';

interface Props {
  bp: Blueprint;
  stage: string;
  /** "PR" or "OP": the step chips read PR-E4.1. */
  prefix: string;
  onStep: (ref: string) => void;
}

export function FsliMapView({ bp, stage, prefix, onStep }: Props) {
  if (!bp.fsli) return null;
  const { rows, checks } = bp.fsli;
  return (
    <section className="mt-8" aria-labelledby="bp-fsli-title">
      <div className="flex flex-wrap items-baseline justify-between gap-3">
        <h2 id="bp-fsli-title" className="font-sans text-lg font-bold">
          {BP_COPY.fsliTitle}
        </h2>
        <span className="text-xs text-muted-foreground">{BP_COPY.fsliHint}</span>
      </div>
      <div className="mt-3 overflow-x-auto rounded-lg border border-border">
        <div className="min-w-[860px]" role="table" aria-labelledby="bp-fsli-title">
          <div className={cn(FR, HEAD)} role="row">
            {BP_COPY.fsliHead.map((h) => (
              <div key={h} role="columnheader">
                {h}
              </div>
            ))}
          </div>
          {rows.map((r) => {
            const on = r.steps.some((s) => STEP.test(s) && s.split('.')[0] === stage);
            return (
              <div key={r.fsli} className={cn(FR, on ? 'bg-bp-amber-wash' : 'bg-card')} role="row" data-on={on || undefined} data-testid="bp-fsli-row">
                <div className="font-semibold" role="cell">
                  {r.fsli}
                </div>
                <div role="cell">{r.statement}</div>
                <div className="flex flex-wrap gap-1" role="cell">
                  {r.steps.map((s) =>
                    STEP.test(s) ? (
                      <button
                        key={s}
                        type="button"
                        onClick={() => onStep(s)}
                        className={cn(
                          'min-h-7 rounded border px-2 font-mono text-xs',
                          s.split('.')[0] === stage ? 'border-bp-amber bg-bp-amber-soft text-bp-amber-ink' : 'border-bp-node-border bg-card text-accent',
                        )}
                      >
                        {prefix}-{s}
                      </button>
                    ) : (
                      <span key={s} className="inline-flex min-h-7 items-center rounded border border-bp-external bg-bp-external px-2 font-mono text-xs text-muted-foreground">
                        {s}
                      </span>
                    ),
                  )}
                </div>
                <div role="cell">{r.driver}</div>
                <div className="font-mono text-xs" role="cell">
                  {r.ueVariable}
                </div>
              </div>
            );
          })}
        </div>
      </div>
      {checks.length > 0 && (
        <>
          <h3 className="mb-2 mt-5 font-sans text-[15px] font-bold" id="bp-recon-title">
            {BP_COPY.reconTitle}
          </h3>
          <div className="overflow-x-auto rounded-lg border border-border">
            <div className="min-w-[760px]" role="table" aria-labelledby="bp-recon-title">
              <div className={cn(CR, HEAD)} role="row">
                {BP_COPY.reconHead.map((h) => (
                  <div key={h} role="columnheader">
                    {h}
                  </div>
                ))}
              </div>
              {checks.map((c) => (
                <div key={c.check} className={cn(CR, 'bg-card')} role="row">
                  <div className="font-semibold" role="cell">
                    {c.check}
                  </div>
                  <div role="cell">{c.fromDrivers}</div>
                  <div role="cell">{c.reported}</div>
                  <div role="cell">{c.when}</div>
                </div>
              ))}
            </div>
          </div>
        </>
      )}
    </section>
  );
}
