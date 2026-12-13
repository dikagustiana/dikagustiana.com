/**
 * Finance in Action, section 06: the index (brief §5.1, §5.2), in two
 * stacked subsections since docs/prd/finance-restructure §1 B: A, Capital in
 * Motion (the 21 conditions with their modules and tagged companies,
 * ConditionList), then B, Company models (the chain, as before). With
 * VITE_WORLD_KAWASAN on, B's header also opens the industrial estate,
 * /finance/kawasan (v2 §2 D); with it off nothing is drawn there.
 *
 * The page body. It takes its registry hook as a prop so that this module
 * imports no data: FiaIndexPage (preview, __FIA_PREVIEW__) hands it the
 * fixtures plus the published models, FiaLiveIndexPage (production,
 * __FIA_LIVE__) the published models alone, and App.tsx picks one at build
 * time. With neither flag /finance/finance-in-action renders the existing
 * FinanceInActionIndex, unchanged. Filter and lens state live in the address
 * so a view can be sent.
 */
import { useEffect, useMemo } from 'react';
import { Link, useLocation, useSearchParams } from 'react-router-dom';
import { PageLayout } from '@/components/layouts/PageLayout';
import { SEO } from '@/components/SEO';
import { ConnectionsToggle } from '@/components/finance-in-action/viewer/ConnectionsToggle';
import { CompanyList } from '@/components/finance-in-action/viewer/CompanyList';
import { ALL, IndexFilters } from '@/components/finance-in-action/viewer/IndexFilters';
import { StageStrip } from '@/components/finance-in-action/viewer/StageStrip';
import { StagePills } from '@/components/finance-in-action/viewer/StagePills';
import { SyntheticBanner } from '@/components/finance-in-action/viewer/SyntheticBanner';
import { LinkRegisterIssues, RejectedPackages } from '@/components/finance-in-action/viewer/RejectedPackages';
import { LinkLayer, LinkLegend } from '@/components/finance-in-action/viewer/links/LinkLayer';
import { LinkCard } from '@/components/finance-in-action/viewer/links/LinkCard';
import { linksFrom, linksTo, placeLinks } from '@/lib/finance-in-action/links';
import type { IndustryLink } from '@/lib/finance-in-action/contract/links';
import type { Registry } from '@/lib/finance-in-action/registry';
import { COPY } from '@/lib/finance-in-action/copy';
import { positionAnchor, subIndustryAnchor, type ChainPosition } from '@/lib/finance-in-action/chain';
import { conditionsUsed } from '@/lib/finance-in-action/conditions';
import { groupAlongChain, type CompanyEntry, type PositionGroup } from '@/lib/finance-in-action/registry';
import type { RegistryHook } from '@/lib/finance-in-action/registryState';
import { PublishedNote } from '@/components/finance-in-action/viewer/PublishedNote';
import { ConditionList } from '@/components/finance-in-action/viewer/ConditionList';
import { companiesByCondition } from '@/lib/finance-in-action/conditionIndex';
import { COMPANY_MODELS_ANCHOR } from '@/lib/finance-in-action/routes';
import { CoverageLine } from '@/components/finance-in-action/viewer/CoverageLine';
import { coverageOf, type Coverage } from '@/lib/finance-in-action/coverage';
import { useSlateProgress } from '@/lib/finance-in-action/slateProgress';
import { WORLD_KAWASAN } from '@/lib/world/flag';
import { WORLD_PATH } from '@/lib/world/constants';

export const PARAM = { query: 'q', condition: 'condition', lens: 'connections', link: 'link' } as const;

function matches(c: CompanyEntry, query: string, condition: string): boolean {
  const q = query.trim().toLowerCase();
  const byText = !q || c.ticker.toLowerCase().includes(q) || c.name.toLowerCase().includes(q);
  const byCondition = condition === ALL || c.conditionIds.includes(Number(condition));
  return byText && byCondition;
}

export function FiaIndex({ useRegistry }: { useRegistry: RegistryHook }) {
  const { reg, published, failure, fixtures } = useRegistry();
  const [params, setParams] = useSearchParams();
  const location = useLocation();
  const query = params.get(PARAM.query) ?? '';
  const condition = params.get(PARAM.condition) ?? ALL;
  const lens = params.get(PARAM.lens) === 'on';
  const linkId = lens ? params.get(PARAM.link) : null;
  const link = linkId ? reg.links.find((l) => l.id === linkId) ?? null : null;

  const update = (patch: Partial<Record<(typeof PARAM)[keyof typeof PARAM], string | null>>) => {
    const next = new URLSearchParams(params);
    for (const [k, v] of Object.entries(patch)) {
      if (v) next.set(k, v);
      else next.delete(k);
    }
    setParams(next, { replace: true });
  };

  const all = useMemo(() => groupAlongChain(reg), [reg]);
  const filtered = useMemo(
    () => groupAlongChain(reg, reg.companies.filter((c) => matches(c, query, condition))),
    [reg, query, condition],
  );
  const conditions = useMemo(() => conditionsUsed(reg.companies.map((c) => c.conditionIds)), [reg]);
  const byCondition = useMemo(() => companiesByCondition(reg), [reg]);
  // The coverage tracker counts every company of a sub-industry, whatever the filters show.
  const progress = useSlateProgress();
  const coverage = useMemo(
    () => new Map(reg.subIndustries.map((s) => [s.code, coverageOf(reg.companies.filter((c) => c.subIndustry === s.code), progress)])),
    [reg, progress],
  );
  // The stages and the distribution and retail nodes share the strip's columns; the layers run under them.
  const stages = all.filter((g) => g.position.kind !== 'layer');
  const drawn = useMemo(() => placeLinks(reg, stages.map((g) => g.position.id)), [reg, stages]);
  const openLink = (id: string) => update({ [PARAM.lens]: 'on', [PARAM.link]: id });
  const layers = all.filter((g) => g.position.kind === 'layer');
  // Every stage, node and layer has a section, so every stage pill has somewhere to go.
  const sections = useMemo(() => groupSections(filtered), [filtered]);
  const anySynthetic = reg.companies.some((c) => c.synthetic);
  const filtering = query.trim() !== '' || condition !== ALL;

  // A breadcrumb or a card can name an anchor; scroll to it once the section exists.
  useEffect(() => {
    if (!location.hash) return;
    const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (target && typeof target.scrollIntoView === 'function') target.scrollIntoView();
  }, [location.hash]);

  return (
    <PageLayout
      role="manager"
      breadcrumbs={[
        { label: 'Home', path: '/' },
        { label: 'Finance', path: '/finance' },
        { label: 'Finance in Action' },
      ]}
    >
      <SEO title={COPY.seoTitle} description={COPY.seoDescription} noindex />
      <div className="container max-w-5xl px-4 py-8 sm:px-8">
        {anySynthetic && <SyntheticBanner />}
        <PublishedNote state={published} failure={failure} fixtures={fixtures} />
        <RejectedPackages rejected={reg.rejected} />
        <LinkRegisterIssues issues={reg.linkIssues} />

        <header className="mb-8 max-w-3xl">
          <span className="mb-3 block font-mono text-[10px] uppercase tracking-[0.2em] text-muted-foreground">{COPY.section}</span>
          {/* OWNER-REPLACEABLE: the H1 and subhead are draft copy (lib/finance-in-action/copy.ts). */}
          <h1 className="font-display text-3xl font-bold leading-tight text-foreground md:text-4xl">{COPY.title}</h1>
          <p className="mt-3 text-base leading-relaxed text-muted-foreground md:text-lg">{COPY.subhead}</p>
        </header>
        {/* Subsection A, then B, on one scroll (docs/prd/finance-restructure §1 B, §3). */}
        <ConditionList index={byCondition} />

        <section id={COMPANY_MODELS_ANCHOR} aria-labelledby={`${COMPANY_MODELS_ANCHOR}-heading`} className="scroll-mt-24">
          <div className="mb-6 flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1 border-b border-border pb-2">
            <h2 id={`${COMPANY_MODELS_ANCHOR}-heading`} className="text-xl font-semibold text-foreground">
              {COPY.companyModels}
            </h2>
            {WORLD_KAWASAN && (
              <Link
                to={WORLD_PATH}
                className="inline-flex min-h-11 items-center text-sm text-accent underline-offset-4 hover:underline focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
                data-fia-kawasan
              >
                {COPY.walkTheEstate}
              </Link>
            )}
          </div>
          <p className="mb-4 text-sm text-muted-foreground">{COPY.companyModelsIntro}</p>
          <div className="mb-8">
            <StagePills groups={all} />
          </div>

          <section aria-labelledby="fia-along-chain" className="mb-10 space-y-4">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <h2 id="fia-along-chain" className="text-xl font-semibold text-foreground">
                {COPY.alongTheChain}
              </h2>
              <div className="flex flex-wrap items-center gap-4">
                {/* "Open the chain map" went with the homepage map (2026-10-29). */}
                <ConnectionsToggle on={lens} onChange={(on) => update({ [PARAM.lens]: on ? 'on' : null, [PARAM.link]: null })} />
              </div>
            </div>
            <StageStrip
              stages={stages}
              layers={layers}
              linkLayer={lens ? <LinkLayer reg={reg} drawn={drawn} columns={stages.length} selected={linkId} onSelect={openLink} /> : undefined}
            />
            {lens && <LinkLegend />}
            {link && <LinkCard key={link.id} reg={reg} link={link} onClose={() => update({ [PARAM.link]: null })} />}
          </section>

          <section aria-label="Filters" className="mb-8">
            <IndexFilters
              query={query}
              onQuery={(q) => update({ [PARAM.query]: q || null })}
              condition={condition}
              onCondition={(c) => update({ [PARAM.condition]: c === ALL ? null : c })}
              conditions={conditions}
            />
          </section>

          <div className="space-y-10">
            {sections.map((s) =>
              s.group ? (
                <section key={s.group.id} id={s.group.id} aria-labelledby={`${s.group.id}-heading`} className="scroll-mt-24 space-y-6">
                  <h2 id={`${s.group.id}-heading`} className="border-b border-border pb-2 text-lg font-semibold text-foreground">
                    {s.group.label}
                  </h2>
                  {s.members.map((g) => (
                    <PositionSection key={g.position.id} group={g} filtering={filtering} lens={lens} reg={reg} onLink={openLink} coverage={coverage} nested />
                  ))}
                </section>
              ) : (
                <PositionSection key={s.members[0].position.id} group={s.members[0]} filtering={filtering} lens={lens} reg={reg} onLink={openLink} coverage={coverage} />
              ),
            )}
          </div>
        </section>
      </div>
    </PageLayout>
  );
}

/** The index's sections: one per position, the nodes of one group gathered under that group's heading. */
function groupSections(groups: PositionGroup[]): { group: ChainPosition['group']; members: PositionGroup[] }[] {
  const out: { group: ChainPosition['group']; members: PositionGroup[] }[] = [];
  for (const g of groups) {
    const group = g.position.group;
    const last = out[out.length - 1];
    if (group && last?.group?.id === group.id) last.members.push(g);
    else out.push({ group, members: [g] });
  }
  return out;
}

function LinkMentions({ reg, code, onLink }: { reg: Registry; code: string; onLink: (id: string) => void }) {
  const out = linksFrom(reg, code);
  const into = linksTo(reg, code);
  if (!out.length && !into.length) return null;
  const item = (l: IndustryLink, word: string, other: string) => (
    <li key={`${word}-${l.id}`}>
      <button
        type="button"
        onClick={() => onLink(l.id)}
        className="inline-flex min-h-11 items-center text-sm font-medium text-accent underline-offset-4 hover:underline focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
      >
        {word} {reg.subIndustry(other)?.name ?? other}
      </button>
    </li>
  );
  return (
    <ul className="flex flex-wrap gap-x-4">
      {out.map((l) => item(l, COPY.feeds, l.to))}
      {into.map((l) => item(l, COPY.fedBy, l.from))}
    </ul>
  );
}

function PositionSection({
  group,
  filtering,
  lens,
  reg,
  onLink,
  coverage,
  nested = false,
}: {
  group: PositionGroup;
  filtering: boolean;
  lens: boolean;
  reg: Registry;
  onLink: (id: string) => void;
  coverage: Map<string, Coverage>;
  /** Inside a group's section: one heading level down. */
  nested?: boolean;
}) {
  const headingId = `${positionAnchor(group.position.id)}-heading`;
  const Heading = nested ? 'h3' : 'h2';
  const SubHeading = nested ? 'h4' : 'h3';
  return (
    <section id={positionAnchor(group.position.id)} aria-labelledby={headingId} className="scroll-mt-24">
      <Heading
        id={headingId}
        className={nested ? 'mb-3 font-mono text-xs font-semibold uppercase tracking-[0.12em] text-muted-foreground' : 'mb-3 border-b border-border pb-2 text-lg font-semibold text-foreground'}
      >
        {group.position.label}
      </Heading>
      {group.subIndustries.length === 0 ? (
        <p className="text-sm italic text-muted-foreground">{COPY.noModels}</p>
      ) : (
        <div className="space-y-6">
          {group.subIndustries.map(({ subIndustry, companies }) => (
            <div key={subIndustry.code} id={subIndustryAnchor(subIndustry.code)} className="scroll-mt-24">
              <div className="mb-2">
                <SubHeading className="text-base font-semibold text-foreground">
                  {subIndustry.name} <span className="font-mono text-xs font-normal text-muted-foreground">{subIndustry.code}</span>
                </SubHeading>
                <p className="text-sm text-muted-foreground">{subIndustry.note}</p>
                {lens && <LinkMentions reg={reg} code={subIndustry.code} onLink={onLink} />}
              </div>
              {companies.length ? (
                <CompanyList companies={companies} />
              ) : (
                <p className="text-sm italic text-muted-foreground">{filtering ? COPY.noMatches : COPY.noModels}</p>
              )}
              {coverage.get(subIndustry.code) && <CoverageLine coverage={coverage.get(subIndustry.code)!} />}
            </div>
          ))}
        </div>
      )}
    </section>
  );
}
