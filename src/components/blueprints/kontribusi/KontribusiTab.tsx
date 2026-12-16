/**
 * The Kontribusi tab (docs/prd/industry-blueprints/README.md §7; mockup DetailKontribusi.dc.html).
 *
 * With per-product figures (src/content/blueprints/contribution/<code>.ts; PRD-06 only, the
 * mockup's), three views: per product, per unit, and the product × unit matrix. Every total is
 * summed here from the lines, except a total the module states with its rounding (then a note says
 * so), and the check banner says whether the three views foot to the same contribution. Without them, the unit view alone, as the Factory K page writes it.
 *
 * The default view is per product for PRD-*, per unit for OPS-* (README §7). A loss's cause links to
 * the stage its hidden pair sits in.
 */
import { useState } from 'react';
import type { Blueprint, Contribution } from '@/lib/blueprints/content';
import { contributionTotals, productContribution, sum1, type LossCause, type ProductContribution } from '@/lib/blueprints/contribution';
import { BP_COPY } from '@/lib/blueprints/copy';
import { fmtN } from '@/lib/blueprints/plan/format';
import { cn } from '@/lib/utils';

type View = 'produk' | 'unit' | 'matriks';

const TABLE = 'w-full border-collapse text-[13px] tabular-nums [&_td]:border-b [&_td]:border-border [&_td]:bg-card [&_td]:px-2.5 [&_td]:py-2 [&_td]:text-right [&_th]:border-b [&_th]:border-border [&_th]:bg-muted/60 [&_th]:px-2.5 [&_th]:py-2 [&_th]:text-right [&_th]:font-semibold [&_th]:text-muted-foreground [&_td:first-child]:text-left [&_th:first-child]:text-left';
const TOTAL = '[&>td]:border-t [&>td]:border-t-foreground [&>td]:font-bold';
const LINK = 'border-0 bg-transparent p-0 text-left font-semibold text-accent underline underline-offset-2';

const money = (x: number) => fmtN(x, 1);
const neg = (x: number) => (x < 0 ? 'text-bp-negative' : undefined);
/** A figure as the K page writes it, "(85.0)", is negative. */
const textNeg = (t: string) => (/^\(.*\)$/.test(t.trim()) ? 'text-bp-negative' : undefined);

function Cause({ cause, goStage }: { cause: LossCause; goStage: (s: string) => void }) {
  return (
    <>
      <br />
      <button type="button" className={cn(LINK, 'text-xs font-medium')} onClick={() => goStage(cause.stage)}>
        {cause.text} · {cause.pair} → {cause.stage}
      </button>
    </>
  );
}

function Pill({ on, onClick, children }: { on: boolean; onClick: () => void; children: string }) {
  return (
    <button
      type="button"
      aria-pressed={on}
      onClick={onClick}
      className={cn('min-h-11 rounded-lg border px-3.5 text-left text-[13px] font-medium', on ? 'border-primary bg-primary text-primary-foreground' : 'border-border bg-card hover:bg-muted')}
    >
      {children}
    </button>
  );
}

/** Bars from revenue down to contribution, widths as a share of revenue; the loss hatched red. */
function Waterfall({ title, lines }: { title: string; lines: { label: string; value: number }[] }) {
  const base = Math.abs(lines[0]?.value ?? 0) || 1;
  const all = [...lines, { label: 'Kontribusi', value: sum1(lines.map((l) => l.value)) }];
  return (
    <div className="border-t border-border bg-card p-4" data-testid="bp-waterfall">
      <div className="mb-2.5 text-[13px] font-bold">{title}</div>
      <div className="grid grid-cols-[170px_minmax(0,1fr)_70px] items-center gap-x-2.5 gap-y-1.5 text-xs tabular-nums">
        {all.map((l, i) => {
          const last = i === all.length - 1;
          const w = `${Math.min(100, Math.round((Math.abs(l.value) / base) * 100))}%`;
          return (
            <div key={l.label} className="contents">
              <span className={cn(last && 'font-bold')}>{l.label}</span>
              <div
                className={cn('h-3.5 rounded-sm', i === 0 ? 'bg-bp-revenue' : !last ? 'bg-fia-cost' : l.value < 0 ? '' : 'bg-fia-assumption-fg')}
                style={{
                  width: w,
                  background: last && l.value < 0 ? 'repeating-linear-gradient(45deg,hsl(var(--bp-negative)) 0 4px,hsl(var(--bp-negative-soft)) 4px 8px)' : undefined,
                }}
                aria-hidden="true"
              />
              <span className={cn('text-right', last && 'font-bold', neg(l.value))}>{money(l.value)}</span>
            </div>
          );
        })}
      </div>
    </div>
  );
}

function Side({
  rows,
  operatingProfit,
  banner,
  actions,
  note,
  goStage,
}: {
  rows: { label: string; value: string; pair?: string; stage?: string }[];
  operatingProfit: { label: string; value: string } | null;
  banner: { ok: boolean; text: string } | null;
  actions: string[];
  note: string | null;
  goStage: (s: string) => void;
}) {
  return (
    <div className="flex min-w-[260px] flex-[1_1_300px] flex-col gap-4">
      <div className="rounded-lg border border-border bg-card p-4 text-[13px] tabular-nums" data-testid="bp-recon">
        <div className="mb-2.5 font-bold">Rekonsiliasi ke laba operasi</div>
        <div className="grid grid-cols-[minmax(0,1fr)_auto] gap-x-3 gap-y-1.5">
          {rows.map((r) => (
            <div key={r.label} className="contents">
              <span>
                {r.label}
                {r.pair && (
                  <>
                    {' · '}
                    {r.stage ? (
                      <button type="button" className={cn(LINK, 'font-medium')} onClick={() => goStage(r.stage!)}>
                        {r.pair}
                      </button>
                    ) : (
                      r.pair
                    )}
                  </>
                )}
              </span>
              <span className="text-right">{r.value}</span>
            </div>
          ))}
          {operatingProfit && (
            <>
              <span className="border-t border-foreground pt-1.5 font-bold">{operatingProfit.label}</span>
              <span className="border-t border-foreground pt-1.5 text-right font-bold" data-testid="bp-operating-profit">
                {operatingProfit.value}
              </span>
            </>
          )}
        </div>
        {banner && (
          <div
            role="status"
            data-testid="bp-check-banner"
            className={cn('mt-3 rounded-md px-2.5 py-2 text-xs', banner.ok ? 'bg-fia-assumption-bg text-fia-assumption-fg' : 'bg-wb-error-bg text-wb-error-fg')}
          >
            {banner.text}
          </div>
        )}
      </div>
      {actions.length > 0 && (
        <div className="rounded-lg border border-border bg-card p-4 text-[13px] leading-relaxed">
          <div className="mb-2 font-bold">Yang bisa dikerjakan</div>
          {actions.map((a) => (
            <div key={a}>• {a}</div>
          ))}
        </div>
      )}
      {note && <p className="text-xs leading-normal text-muted-foreground">{note}</p>}
    </div>
  );
}

function WithProducts({ c, goStage, defaultView }: { c: ProductContribution; goStage: (s: string) => void; defaultView: View }) {
  const [view, setView] = useState<View>(defaultView);
  const t = contributionTotals(c);
  const rev = sum1(c.products.map((p) => p.revenue));
  const cost = sum1(c.products.map((p) => p.cost));
  const views: [View, string][] = [
    ['produk', 'Per produk'],
    ['unit', c.unitView],
    ['matriks', c.matrixView],
  ];
  const roundingNote = c.rounding && t.gaps.length > 0 && (
    <p data-testid="bp-rounding-note" className="border-t border-border bg-card px-4 py-3 text-xs text-muted-foreground">
      {c.rounding.note}
    </p>
  );
  const banner = t.ties
    ? { ok: true, text: `✓ Σ per produk = Σ per ${c.unitLabel} = Σ matriks = ${money(t.products)}` }
    : { ok: false, text: `Σ per produk ${money(t.products)}, Σ per ${c.unitLabel} ${money(t.units)}, Σ matriks ${money(t.matrix)}: tidak sama.` };

  return (
    <>
      <div className="mt-6 flex flex-wrap items-center justify-between gap-3">
        <div className="flex flex-wrap gap-1.5" role="group" aria-label="Tampilan kontribusi">
          {views.map(([v, label]) => (
            <Pill key={v} on={view === v} onClick={() => setView(v)}>
              {label}
            </Pill>
          ))}
        </div>
        <span className="text-xs text-muted-foreground">{c.note}</span>
      </div>
      <div className="mt-4 flex flex-wrap items-start gap-6">
        <div className="min-w-0 flex-[999_1_620px] overflow-x-auto rounded-lg border border-border">
          {view === 'produk' && (
            <table className={TABLE} data-testid="bp-k-produk">
              <thead>
                <tr>
                  <th>Produk</th>
                  <th>Pendapatan</th>
                  <th>Biaya dibebankan</th>
                  <th>Kontribusi</th>
                  <th>% pendapatan</th>
                </tr>
              </thead>
              <tbody>
                {c.products.map((p) => (
                  <tr key={p.product}>
                    <td>
                      {p.product}
                      {p.cause && <Cause cause={p.cause} goStage={goStage} />}
                    </td>
                    <td>{money(p.revenue)}</td>
                    <td>{money(p.cost)}</td>
                    <td className={neg(p.contribution)}>{money(p.contribution)}</td>
                    <td className={neg(p.contribution)}>{fmtN((p.contribution / p.revenue) * 100, 1, '%')}</td>
                  </tr>
                ))}
                <tr className={TOTAL}>
                  <td>Jumlah</td>
                  <td>{money(rev)}</td>
                  <td>{money(cost)}</td>
                  <td className={neg(t.products)}>{money(t.products)}</td>
                  <td className={neg(t.products)}>{fmtN((t.products / rev) * 100, 1, '%')}</td>
                </tr>
              </tbody>
            </table>
          )}
          {view === 'unit' && (
            <>
              <table className={TABLE} data-testid="bp-k-unit">
                <thead>
                  <tr>
                    <th>{c.unitHead}</th>
                    {c.measureColumns.map((m) => (
                      <th key={m.label}>{m.label}</th>
                    ))}
                    <th>Pendapatan</th>
                    {c.costColumns.map((h) => (
                      <th key={h}>{h}</th>
                    ))}
                    <th>Kontribusi</th>
                  </tr>
                </thead>
                <tbody>
                  {c.units.map((u) => (
                    <tr key={u.unit}>
                      <td>
                        {u.unit}
                        {u.cause && <Cause cause={u.cause} goStage={goStage} />}
                      </td>
                      {u.measures.map((m, i) => (
                        <td key={i}>{m === null ? '' : fmtN(m, c.measureColumns[i].decimals)}</td>
                      ))}
                      <td>{money(u.revenue)}</td>
                      {u.costs.map((x, i) => (
                        <td key={i}>{money(x)}</td>
                      ))}
                      <td className={neg(u.contribution)}>{money(u.contribution)}</td>
                    </tr>
                  ))}
                  <tr className={TOTAL}>
                    <td>Jumlah</td>
                    {c.measureColumns.map((m, i) => (
                      <td key={m.label}>{m.total ? fmtN(c.units.reduce((s, u) => s + (u.measures[i] ?? 0), 0), m.decimals) : ''}</td>
                    ))}
                    <td>{money(sum1(c.units.map((u) => u.revenue)))}</td>
                    {c.costColumns.map((h, i) => (
                      <td key={h}>{money(t.unitCosts[i])}</td>
                    ))}
                    <td className={neg(t.units)}>{money(t.units)}</td>
                  </tr>
                </tbody>
              </table>
              {roundingNote}
              <Waterfall title={c.waterfall.title} lines={c.waterfall.lines} />
            </>
          )}
          {view === 'matriks' && (
            <>
              <table className={TABLE} data-testid="bp-k-matriks">
                <thead>
                  <tr>
                    <th>Produk × {c.unitLabel}</th>
                    {c.matrixColumns.map((m) => (
                      <th key={m}>{m}</th>
                    ))}
                    <th>Jumlah</th>
                  </tr>
                </thead>
                <tbody>
                  {c.products.map((p, i) => (
                    <tr key={p.product}>
                      <td>{p.matrixLabel ?? p.product}</td>
                      {c.matrix[i].map((x, j) => (
                        <td key={j} className={neg(x)}>
                          {money(x)}
                        </td>
                      ))}
                      <td className={neg(sum1(c.matrix[i]))}>{money(sum1(c.matrix[i]))}</td>
                    </tr>
                  ))}
                  <tr className={TOTAL}>
                    <td>Jumlah</td>
                    {c.matrixColumns.map((m, j) => {
                      const x = sum1(c.matrix.map((row) => row[j]));
                      return (
                        <td key={m} className={neg(x)}>
                          {money(x)}
                        </td>
                      );
                    })}
                    <td className={neg(t.matrix)}>{money(t.matrix)}</td>
                  </tr>
                </tbody>
              </table>
              {roundingNote}
              <p className="border-t border-border bg-card px-4 py-3 text-xs text-muted-foreground">{c.matrixNote}</p>
            </>
          )}
        </div>
        <Side
          rows={[{ label: 'Jumlah kontribusi', value: money(t.units) }, ...c.reconciliation.map((r) => ({ label: r.label, value: money(r.value), pair: r.pair, stage: r.stage }))]}
          operatingProfit={{ label: c.operatingProfitLabel, value: money(t.operatingProfit) }}
          banner={banner}
          actions={c.actions}
          note={c.liveNote}
          goStage={goStage}
        />
      </div>
    </>
  );
}

/** The unit view alone, as the Factory K page writes it. */
function UnitsOnly({ k, goStage }: { k: Contribution; goStage: (s: string) => void }) {
  const unit = k.unitLabel || 'unit';
  const recon = k.reconciliation;
  const last = recon[recon.length - 1];
  const hasProfit = !!last && /laba operasi/i.test(last.label);
  const parse = (t: string) => {
    const s = t.trim();
    const n = parseFloat(s.replace(/[(),]/g, ''));
    return Number.isFinite(n) ? (/^\(.*\)$/.test(s) ? -n : n) : null;
  };
  const wfLines = (k.waterfall?.lines ?? []).filter((l) => !/^kontribusi$/i.test(l.label.trim())).map((l) => ({ label: l.label, value: parse(l.value) }));
  return (
    <>
      <div className="mt-6 flex flex-wrap items-center justify-between gap-3">
        <span className="inline-flex min-h-11 items-center rounded-lg border border-primary bg-primary px-3.5 text-[13px] font-medium text-primary-foreground">{`Per ${unit}`}</span>
      </div>
      <div className="mt-4 flex flex-wrap items-start gap-6">
        <div className="min-w-0 flex-[999_1_620px] overflow-x-auto rounded-lg border border-border">
          {k.units ? (
            <table className={TABLE} data-testid="bp-k-unit">
              <thead>
                <tr>
                  {k.units.header.map((h) => (
                    <th key={h}>{h}</th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {k.units.rows.map((r, i) => (
                  <tr key={i} className={cn(/^jumlah$/i.test(r[0]?.trim() ?? '') && TOTAL)}>
                    {r.map((cell, j) => (
                      <td key={j} className={j > 0 ? textNeg(cell) : undefined}>
                        {cell}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          ) : (
            <p className="bg-card p-4 text-sm text-muted-foreground">{BP_COPY.kontribusiSoonBody}</p>
          )}
          {k.waterfall && wfLines.length > 1 && wfLines.every((l) => l.value !== null) && (
            <Waterfall title={k.waterfall.title} lines={wfLines as { label: string; value: number }[]} />
          )}
        </div>
        {(recon.length > 0 || k.actions.length > 0) && (
          <Side
            rows={(hasProfit ? recon.slice(0, -1) : recon).map((r) => ({ label: r.label, value: r.value }))}
            operatingProfit={hasProfit ? { label: last.label, value: last.value } : null}
            banner={null}
            actions={k.actions}
            note={null}
            goStage={goStage}
          />
        )}
      </div>
    </>
  );
}

export function KontribusiTab({ code, bp, goStage }: { code: string; bp: Blueprint | null; goStage: (stage: string) => void }) {
  const figures = productContribution(code);
  if (figures) return <WithProducts c={figures} goStage={goStage} defaultView={code.startsWith('OPS-') ? 'unit' : 'produk'} />;
  if (bp?.contribution) return <UnitsOnly k={bp.contribution} goStage={goStage} />;
  return <p className="mt-6 text-sm text-muted-foreground">{BP_COPY.kontribusiSoonBody}</p>;
}
