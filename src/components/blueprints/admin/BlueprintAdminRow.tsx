/**
 * One code on /admin/blueprints: the index entry (code, name, group) beside its database row, registered or
 * not, the three tab statuses, published state and current version. Expanding a registered row shows its
 * version history, the add-version form, publish/unpublish and the linked Finance modules.
 */
import { Fragment, useState } from 'react';
import { ChevronDown, ChevronRight } from 'lucide-react';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { TableCell, TableRow } from '@/components/ui/table';
import {
  STATUS_FIELDS,
  TAB_STATUSES,
  useRegisterBlueprint,
  useSetStatuses,
  type ModuleRef,
  type StatusField,
  type TabStatus,
} from '@/hooks/queries/useBlueprints';
import { AddVersionForm } from './AddVersionForm';
import { ModuleLinks } from './ModuleLinks';
import { PublishControls } from './PublishControls';
import { VersionHistory } from './VersionHistory';
import type { AdminLine } from './mergeIndex';

export const ADMIN_COLUMNS = 9;

const SELECT_CLASS =
  'h-8 rounded-md border border-input bg-background px-2 text-xs focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring disabled:opacity-50';

interface Props {
  line: AdminLine;
  modules: ModuleRef[];
  hasContent: boolean;
}

export function BlueprintAdminRow({ line, modules, hasContent }: Props) {
  const { code, entry, row } = line;
  const [open, setOpen] = useState(false);
  const register = useRegisterBlueprint();
  const statuses = useSetStatuses();
  const name = row?.name_id ?? entry?.nameId ?? '';
  const nameEn = row?.name_en || entry?.nameEn || '';
  const group = row?.group ?? entry?.group ?? '';
  const detailsId = `blueprint-admin-${code}`;

  return (
    <Fragment>
      <TableRow data-blueprint-admin={code}>
        <TableCell className="font-mono text-xs">{code}</TableCell>
        <TableCell>
          <p className="font-medium">{name}</p>
          {nameEn && <p className="text-xs text-muted-foreground">{nameEn}</p>}
          {!entry && <p className="text-xs text-destructive">Not in the content index</p>}
        </TableCell>
        <TableCell className="text-sm">{group}</TableCell>
        <TableCell>
          {row ? (
            <Badge variant="outline">Registered</Badge>
          ) : entry ? (
            <span className="inline-flex flex-col items-start gap-1">
              <Button type="button" size="sm" variant="outline" disabled={register.isPending} onClick={() => register.mutate(entry)}>
                {register.isPending ? 'Registering…' : 'Register'}
              </Button>
              {register.isError && (
                <span role="alert" className="text-xs text-destructive">
                  {register.error instanceof Error ? register.error.message : 'Could not register.'}
                </span>
              )}
            </span>
          ) : null}
        </TableCell>
        {STATUS_FIELDS.map(({ field, label }) => (
          <TableCell key={field}>
            <select
              aria-label={`${code} ${label} status`}
              className={SELECT_CLASS}
              disabled={!row || statuses.isPending}
              value={row?.[field] ?? 'segera'}
              onChange={(e) => statuses.mutate({ code, [field as StatusField]: e.target.value as TabStatus })}
            >
              {TAB_STATUSES.map((s) => (
                <option key={s} value={s}>
                  {s}
                </option>
              ))}
            </select>
          </TableCell>
        ))}
        <TableCell>
          {row ? (
            <span className="inline-flex flex-col items-start gap-1">
              <Badge variant={row.published ? 'default' : 'outline'}>{row.published ? 'Published' : 'Draft'}</Badge>
              {row.current_version && <span className="font-mono text-xs text-muted-foreground">v{row.current_version}</span>}
            </span>
          ) : (
            <span className="text-xs text-muted-foreground">—</span>
          )}
        </TableCell>
        <TableCell className="text-right">
          <Button
            type="button"
            size="sm"
            variant="ghost"
            disabled={!row}
            aria-expanded={open}
            aria-controls={detailsId}
            aria-label={`${open ? 'Hide' : 'Show'} ${code} versions`}
            onClick={() => setOpen((o) => !o)}
          >
            {open ? <ChevronDown className="h-4 w-4" aria-hidden /> : <ChevronRight className="h-4 w-4" aria-hidden />}
          </Button>
        </TableCell>
      </TableRow>
      {statuses.isError && (
        <TableRow>
          <TableCell colSpan={ADMIN_COLUMNS} role="alert" className="text-xs text-destructive">
            {statuses.error instanceof Error ? statuses.error.message : 'The status could not be saved.'}
          </TableCell>
        </TableRow>
      )}
      {open && row && (
        <TableRow id={detailsId} className="bg-muted/30 hover:bg-muted/30">
          <TableCell colSpan={ADMIN_COLUMNS} className="p-4">
            <div className="grid gap-6 lg:grid-cols-2">
              <section aria-label={`${code} history and publishing`} className="space-y-4">
                <h3 className="text-sm font-semibold">Versions</h3>
                <VersionHistory code={code} versions={row.blueprint_versions} current={row.current_version} />
                <PublishControls key={`${row.current_version}-${row.blueprint_versions.length}`} row={row} />
              </section>
              <section aria-label={`${code} new version and modules`} className="space-y-6">
                <div className="space-y-2">
                  <h3 className="text-sm font-semibold">Add a version</h3>
                  <AddVersionForm code={code} takenVersions={row.blueprint_versions.map((v) => v.version)} hasContent={hasContent} />
                </div>
                <ModuleLinks key={(row.blueprint_modules ?? []).map((m) => m.module_id).join(',')} row={row} modules={modules} />
              </section>
            </div>
          </TableCell>
        </TableRow>
      )}
    </Fragment>
  );
}
