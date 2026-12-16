/**
 * /admin/blueprints (docs/prd/industry-blueprints §8), behind RequireAdmin: every code in the content index
 * beside its database row. Register a code, set its three tab statuses, add versions (with the plan .xlsx and
 * the two attestations), publish or unpublish, and link Finance modules. RLS is what stops anyone else: every
 * write is admin-only, and the database refuses a publish at a version whose attestations are not both true.
 *
 * The content (flowcharts, steps, plans) is the JSON the build script commits; nothing here edits it.
 */
import { useMemo } from 'react';
import { Link } from 'react-router-dom';
import { PageLayout } from '@/components/layouts/PageLayout';
import { SEO } from '@/components/SEO';
import { ErrorState, LoadingState } from '@/components/states';
import { Table, TableBody, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import { BlueprintAdminRow } from '@/components/blueprints/admin/BlueprintAdminRow';
import { mergeIndex } from '@/components/blueprints/admin/mergeIndex';
import { useAdminBlueprints, useFinanceModuleOptions } from '@/hooks/queries/useBlueprints';
import { hasContent, indexEntries } from '@/lib/blueprints/registry';
import { BLUEPRINTS_PATH } from '@/lib/blueprints/routes';

export const CONTENT_NOTE = 'Content comes from the build script (npm run build:blueprints), not from this page.';

export default function AdminBlueprints() {
  const { data: rows, isLoading, error, refetch } = useAdminBlueprints();
  const { data: modules } = useFinanceModuleOptions();
  const entries = useMemo(() => indexEntries(), []);
  const lines = useMemo(() => mergeIndex(entries, rows ?? []), [entries, rows]);
  const registered = rows?.length ?? 0;
  const published = rows?.filter((r) => r.published).length ?? 0;

  return (
    <PageLayout
      role="manager"
      breadcrumbs={[{ label: 'Home', path: '/' }, { label: 'Admin', path: '/admin/dashboard' }, { label: 'Industry Blueprints' }]}
    >
      <SEO title="Industry Blueprints — Admin" description="Register, version and publish industry blueprints." noindex />
      <div className="container max-w-6xl py-8">
        <div className="mb-2 flex flex-wrap items-baseline justify-between gap-3">
          <h1 className="font-display text-3xl font-bold">Industry Blueprints</h1>
          <Link to={BLUEPRINTS_PATH} className="text-sm text-accent hover:underline">
            Open {BLUEPRINTS_PATH}
          </Link>
        </div>
        <p className="mb-6 text-sm text-muted-foreground">{CONTENT_NOTE}</p>
        {error ? (
          <ErrorState title="Couldn't load the blueprints" message="The list could not be fetched just now." onRetry={() => refetch()} />
        ) : isLoading ? (
          <LoadingState />
        ) : (
          <>
            <p className="mb-3 text-xs text-muted-foreground">
              {entries.length} in the content index · {registered} registered · {published} published
            </p>
            {lines.length === 0 ? (
              <p className="text-sm italic text-muted-foreground">
                The content index is empty: run npm run build:blueprints, commit src/content/blueprints/, and deploy.
              </p>
            ) : (
              <Table>
                <TableHeader>
                  <TableRow>
                    <TableHead>Code</TableHead>
                    <TableHead>Name</TableHead>
                    <TableHead>Group</TableHead>
                    <TableHead>Registered</TableHead>
                    <TableHead>Process</TableHead>
                    <TableHead>Plan</TableHead>
                    <TableHead>Kontribusi</TableHead>
                    <TableHead>Published</TableHead>
                    <TableHead className="text-right">
                      <span className="sr-only">Details</span>
                    </TableHead>
                  </TableRow>
                </TableHeader>
                <TableBody>
                  {lines.map((line) => (
                    <BlueprintAdminRow key={line.code} line={line} modules={modules ?? []} hasContent={hasContent(line.code)} />
                  ))}
                </TableBody>
              </Table>
            )}
          </>
        )}
      </div>
    </PageLayout>
  );
}
