/**
 * /finance/blueprints (docs/prd/industry-blueprints/README.md §4; mockup Index.dc.html): the 56
 * sub-industries from Flowchart Factory, grouped, filterable by group. A card opens its blueprint only
 * when the blueprint's row is published; the badges say which tabs are ready.
 *
 * The list is the committed index (src/content/blueprints/index.json); whether a card opens comes from
 * public.blueprints. If that read fails, every card stays closed: the page never opens a blueprint the
 * owner has not published.
 */
import { Link, useSearchParams } from 'react-router-dom';
import { PageLayout } from '@/components/layouts/PageLayout';
import { PAGE_COLUMN } from '@/components/layouts/pageColumn';
import { SEO } from '@/components/SEO';
import { usePublishedBlueprints } from '@/hooks/queries/useBlueprints';
import { GROUPS, type BlueprintGroup, type IndexEntry } from '@/lib/blueprints/content';
import { BP_COPY } from '@/lib/blueprints/copy';
import { indexEntries } from '@/lib/blueprints/registry';
import { blueprintPath } from '@/lib/blueprints/routes';
import { cardStatus, type CardStatus, type StatusRow } from '@/lib/blueprints/status';
import { cn } from '@/lib/utils';

const GROUP_PARAM = 'grup';

const isGroup = (v: string | null): v is BlueprintGroup => !!v && (GROUPS as readonly string[]).includes(v);

function Badge({ ready, children }: { ready: boolean; children: string }) {
  return (
    <span
      className={cn(
        'rounded-full border px-2 py-0.5 text-[11px] font-semibold',
        ready ? 'border-fia-assumption-fg bg-fia-assumption-bg text-fia-assumption-fg' : 'border-border bg-muted/40 text-muted-foreground',
      )}
    >
      {children}
    </span>
  );
}

function CardBody({ entry, status }: { entry: IndexEntry; status: CardStatus }) {
  return (
    <>
      <div className="flex justify-between gap-2 text-[11px] text-muted-foreground">
        <span className="font-mono">{entry.code}</span>
        <span>{BP_COPY.stages(entry.stageCount)}</span>
      </div>
      <div>
        <h3 className="bp-card-title font-display text-[19px] font-bold leading-tight">{entry.nameId}</h3>
        <p className="mt-0.5 text-xs text-muted-foreground">{entry.nameEn}</p>
      </div>
      {entry.root && (
        <p className="text-xs leading-normal text-muted-foreground">
          <span className="font-semibold text-foreground">{entry.root}</span>
          {entry.drivers.length > 0 && <> ← {entry.drivers.join(', ')}</>}
        </p>
      )}
      <div className="mt-auto flex flex-wrap gap-1.5">
        <Badge ready>{BP_COPY.process}</Badge>
        <Badge ready={status.plan === 'ready'}>{status.plan === 'ready' ? BP_COPY.planReady : BP_COPY.planSoon}</Badge>
        <Badge ready={status.kontribusi === 'ready'}>{status.kontribusi === 'ready' ? BP_COPY.kontribusiReady : BP_COPY.kontribusiSoon}</Badge>
      </div>
      {!status.linked && <span className="sr-only">{BP_COPY.notYetLinked}</span>}
    </>
  );
}

const CARD = 'flex min-h-[208px] flex-col gap-2.5 rounded-lg border border-border bg-card p-[18px] text-foreground';

function BlueprintCard({ entry, status }: { entry: IndexEntry; status: CardStatus }) {
  if (!status.linked) {
    return (
      <div className={CARD} data-testid={`bp-card-${entry.code}`} data-linked="false">
        <CardBody entry={entry} status={status} />
      </div>
    );
  }
  return (
    <Link
      to={blueprintPath(entry.code)}
      className={cn(CARD, 'no-underline transition-colors hover:border-accent [&:hover_.bp-card-title]:text-accent focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-accent')}
      data-testid={`bp-card-${entry.code}`}
      data-linked="true"
    >
      <CardBody entry={entry} status={status} />
    </Link>
  );
}

export default function BlueprintsIndex() {
  const [params, setParams] = useSearchParams();
  const raw = params.get(GROUP_PARAM);
  const group = isGroup(raw) ? raw : null;
  const { data: rows } = usePublishedBlueprints();
  const rowOf = new Map<string, StatusRow>((rows ?? []).map((r) => [r.code, r]));

  const entries = indexEntries().filter((e) => !group || e.group === group);
  const sections = GROUPS.map((g) => ({ name: g, items: entries.filter((e) => e.group === g) })).filter((s) => s.items.length > 0);

  const pick = (g: BlueprintGroup | null) => {
    const next = new URLSearchParams(params);
    if (g) next.set(GROUP_PARAM, g);
    else next.delete(GROUP_PARAM);
    setParams(next, { replace: true });
  };

  const chips: { label: string; value: BlueprintGroup | null }[] = [{ label: BP_COPY.all, value: null }, ...GROUPS.map((g) => ({ label: g, value: g }))];

  return (
    <PageLayout
      width="blueprint"
      breadcrumbs={[{ label: 'Home', path: '/' }, { label: 'Finance', path: '/finance' }, { label: BP_COPY.title }]}
    >
      <SEO title={BP_COPY.title} description={BP_COPY.cardLine} />
      <div className={cn(PAGE_COLUMN.blueprint, 'pb-16 pt-8')}>
        <h1 className="mb-2 font-display text-3xl font-bold leading-tight md:text-[40px]">{BP_COPY.title}</h1>
        <p className="mb-2 max-w-[720px] text-base leading-relaxed text-muted-foreground">{BP_COPY.lede}</p>
        <p className="mb-7 text-[13px] text-muted-foreground">{BP_COPY.illustrative}</p>

        <div className="flex flex-wrap gap-2 border-b border-border pb-5" role="group" aria-label="Grup sub-industri">
          {chips.map((c) => {
            const on = c.value === group;
            return (
              <button
                key={c.label}
                type="button"
                aria-pressed={on}
                onClick={() => pick(c.value)}
                className={cn(
                  'min-h-11 rounded-full border px-3.5 text-[13px]',
                  on ? 'border-primary bg-primary font-semibold text-primary-foreground' : 'border-border bg-card font-medium text-foreground hover:bg-muted',
                )}
              >
                {c.label}
              </button>
            );
          })}
        </div>

        {entries.length === 0 ? (
          <p className="mt-3 text-[13px] text-muted-foreground">{BP_COPY.noIndex}</p>
        ) : (
          <p className="mt-3 text-[13px] text-muted-foreground" data-testid="bp-summary">
            {BP_COPY.summary(entries.length)}
          </p>
        )}

        {sections.map((s) => (
          <section key={s.name} className="mt-9" aria-labelledby={`bp-group-${GROUPS.indexOf(s.name)}`}>
            <div className="mb-4 flex items-baseline justify-between gap-4 border-b border-foreground pb-2.5">
              <h2 id={`bp-group-${GROUPS.indexOf(s.name)}`} className="font-sans text-xl font-bold">
                {s.name}
              </h2>
              <span className="text-xs text-muted-foreground">{BP_COPY.groupCount(s.items.length)}</span>
            </div>
            <div className="grid grid-cols-[repeat(auto-fill,minmax(260px,1fr))] gap-4">
              {s.items.map((e) => (
                <BlueprintCard key={e.code} entry={e} status={cardStatus(e.code, rowOf.get(e.code))} />
              ))}
            </div>
          </section>
        ))}

        <section className="mt-12 rounded-lg border border-dashed border-border p-5">
          <h2 className="mb-1.5 font-sans text-lg font-bold">
            {BP_COPY.crossIndustry} <span className="text-xs font-medium text-muted-foreground">{BP_COPY.soon}</span>
          </h2>
          <p className="text-sm leading-relaxed text-muted-foreground">{BP_COPY.crossIndustryText}</p>
        </section>
      </div>
    </PageLayout>
  );
}
