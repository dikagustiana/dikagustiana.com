/**
 * /finance/blueprints/:code (docs/prd/industry-blueprints/README.md §5–§7; mockups Detail,
 * DetailPlan, DetailKontribusi): one blueprint, three tabs. The URL carries the tab and where in it
 * the reader is (?tab=process|plan|kontribusi&stage=E2&step=E2.1, ?tab=plan&sheet=as&cell=C17), so
 * every cross-link is a link and the back button retraces it.
 *
 * A blueprint opens when its row in public.blueprints is published, or for the admin, who previews
 * it before publishing. A failed read is treated as not published. The reader's edits to the plan's
 * assumptions live here, so they survive moving between tabs.
 */
import { useCallback, useMemo, useState } from 'react';
import { Link, useNavigate, useParams, useSearchParams } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import { PageLayout } from '@/components/layouts/PageLayout';
import { PAGE_COLUMN } from '@/components/layouts/pageColumn';
import { SEO } from '@/components/SEO';
import { Skeleton } from '@/components/ui/skeleton';
import { ProcessTab } from '@/components/blueprints/process/ProcessTab';
import { PlanTab } from '@/components/blueprints/plan/PlanTab';
import { KontribusiTab } from '@/components/blueprints/kontribusi/KontribusiTab';
import { useAuth } from '@/contexts/AuthContext';
import { useBlueprintRow } from '@/hooks/queries/useBlueprints';
import { CODE_SHAPE } from '@/lib/blueprints/content';
import { BP_COPY } from '@/lib/blueprints/copy';
import { buildPlan, assumptionRow } from '@/lib/blueprints/plan/build';
import type { PlanEdits } from '@/lib/blueprints/plan/model';
import { entryOf, loadBlueprint, loadPlan } from '@/lib/blueprints/registry';
import { BLUEPRINTS_PATH, TABS, blueprintPath, readDetailState, type BlueprintTab, type DetailState } from '@/lib/blueprints/routes';
import { cn } from '@/lib/utils';

function Shell({ crumbs, children }: { crumbs: { label: string; path?: string }[]; children: React.ReactNode }) {
  return (
    <PageLayout width="blueprint" breadcrumbs={[{ label: 'Home', path: '/' }, { label: 'Finance', path: '/finance' }, { label: BP_COPY.title, path: BLUEPRINTS_PATH }, ...crumbs]}>
      <div className={cn(PAGE_COLUMN.blueprint, 'pb-16 pt-4')}>{children}</div>
    </PageLayout>
  );
}

function Notice({ text }: { text: string }) {
  return (
    <div className="mt-8" data-testid="bp-notice">
      <p className="text-base">{text}</p>
      <Link to={BLUEPRINTS_PATH} className="mt-3 inline-block text-sm font-semibold text-accent underline underline-offset-2">
        {BP_COPY.backToIndex}
      </Link>
    </div>
  );
}

export default function BlueprintDetail() {
  const { code = '' } = useParams();
  const [params] = useSearchParams();
  const navigate = useNavigate();
  const state = readDetailState(params);
  const tab: BlueprintTab = state.tab ?? 'process';

  const entry = CODE_SHAPE.test(code) ? entryOf(code) : undefined;
  const { isAdmin, isLoading: authLoading } = useAuth();
  const { data: row, isLoading: rowLoading } = useBlueprintRow(entry ? code : undefined);
  const open = !!row?.published || isAdmin;

  const content = useQuery({ queryKey: ['blueprint-content', code], queryFn: () => loadBlueprint(code), enabled: !!entry && open, staleTime: Infinity });
  const planDef = useQuery({ queryKey: ['blueprint-plan', code], queryFn: () => loadPlan(code), enabled: !!entry && open, staleTime: Infinity });
  const plan = useMemo(() => (planDef.data ? buildPlan(planDef.data) : null), [planDef.data]);
  const [edits, setEdits] = useState<PlanEdits>({});

  const go = useCallback((next: DetailState) => navigate(blueprintPath(code, next)), [navigate, code]);
  const goStage = useCallback((stage: string, step?: string) => go({ tab: 'process', stage, step }), [go]);
  const goDriver = useCallback(
    (rowKey: string) => {
      if (!plan) return;
      const r = assumptionRow(plan, rowKey);
      if (r) go({ tab: 'plan', sheet: plan.def.assumptionsSheet, cell: `C${r}` });
    },
    [go, plan],
  );

  if (!entry) {
    return (
      <Shell crumbs={[]}>
        <SEO title={BP_COPY.title} description={BP_COPY.cardLine} />
        <Notice text={BP_COPY.notFound} />
      </Shell>
    );
  }

  const crumbs = [{ label: entry.group, path: `${BLUEPRINTS_PATH}?grup=${encodeURIComponent(entry.group)}` }, { label: entry.nameId }];
  const title = `${entry.nameId} · ${BP_COPY.title}`;

  if (authLoading || rowLoading) {
    return (
      <Shell crumbs={crumbs}>
        <SEO title={title} description={BP_COPY.cardLine} />
        <Skeleton className="mt-6 h-24 w-full" />
        <Skeleton className="mt-6 h-96 w-full" />
      </Shell>
    );
  }

  if (!open) {
    return (
      <Shell crumbs={crumbs}>
        <SEO title={title} description={BP_COPY.cardLine} />
        <h1 className="mt-4 font-display text-3xl font-bold md:text-[40px]">{entry.nameId}</h1>
        <Notice text={BP_COPY.notPublished} />
      </Shell>
    );
  }

  const bp = content.data ?? null;
  const version = row?.current_version ? ` · v${row.current_version}` : '';
  const subtitle = bp?.scope ? `${entry.nameEn} · ${bp.scope}` : entry.nameEn;

  return (
    <Shell crumbs={crumbs}>
      <SEO title={title} description={`${entry.nameId} (${entry.nameEn}): ${BP_COPY.cardLine}`} />
      <div className="mt-4 flex flex-wrap items-end justify-between gap-4">
        <div>
          <div className="font-mono text-xs text-muted-foreground" data-testid="bp-code-line">
            {entry.code} · {BP_COPY.stages(entry.stageCount)}
            {version}
          </div>
          <h1 className="my-1 font-display text-3xl font-bold leading-tight md:text-[40px]">{entry.nameId}</h1>
          <div className="text-sm text-muted-foreground">{subtitle}</div>
        </div>
        <p className="max-w-[380px] text-[13px] leading-normal text-muted-foreground">{BP_COPY.noCompanies}</p>
      </div>

      <div role="tablist" aria-label={BP_COPY.tabsLabel} className="mt-6 flex flex-wrap border-b border-border">
        {TABS.map((t) => (
          <button
            key={t}
            type="button"
            role="tab"
            id={`bp-tab-${t}`}
            aria-selected={tab === t}
            aria-controls={`bp-panel-${t}`}
            onClick={() => go({ tab: t })}
            className={cn(
              'mr-6 min-h-12 border-b-[3px] px-1 text-[15px] font-semibold',
              tab === t ? 'border-accent text-foreground' : 'border-transparent text-muted-foreground hover:text-foreground',
            )}
          >
            {BP_COPY.tabs[t]}
          </button>
        ))}
      </div>

      <div role="tabpanel" id={`bp-panel-${tab}`} aria-labelledby={`bp-tab-${tab}`}>
        {content.isLoading || planDef.isLoading ? (
          <Skeleton className="mt-6 h-96 w-full" />
        ) : tab === 'process' ? (
          bp ? (
            <ProcessTab bp={bp} plan={plan} stage={state.stage} step={state.step} goStage={goStage} goDriver={goDriver} />
          ) : (
            <p className="mt-6 text-sm text-muted-foreground">{BP_COPY.noProcess}</p>
          )
        ) : tab === 'plan' ? (
          plan ? (
            <PlanTab
              wb={plan}
              bp={bp}
              sheet={state.sheet}
              cell={state.cell}
              edits={edits}
              setEdits={setEdits}
              goStep={goStage}
            />
          ) : (
            <p className="mt-6 text-sm text-muted-foreground">{BP_COPY.planSoonBody}</p>
          )
        ) : (
          <KontribusiTab code={code} bp={bp} goStage={goStage} />
        )}
      </div>
    </Shell>
  );
}
