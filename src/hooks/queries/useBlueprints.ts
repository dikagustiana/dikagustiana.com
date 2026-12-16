/**
 * Industry Blueprints, the database side (docs/prd/industry-blueprints/README.md §8). Replaces useToolkits.
 *
 * Tables: public.blueprints, public.blueprint_versions and public.blueprint_modules
 * (supabase/migrations/20261216120000_industry_blueprints.sql). Readers see published blueprints and their
 * attested versions only (RLS); the admin sees and writes every row. The content itself (flowcharts, steps,
 * plans) is not here: it is the JSON the build script commits (src/lib/blueprints/registry.ts).
 *
 * The publish gate is the server's: published = true only at a current_version whose checks are both true
 * (blueprints_publish_checks). The admin form disables Add until both boxes are ticked, and the database
 * refuses a publish at a version without them, whatever the form did. Its refusals carry the constraint
 * name in the message; refusalMessage() turns them into sentences.
 *
 * Files: R2, through the blueprint-file edge function (src/lib/blueprintFile.ts). Adding a version uploads
 * the optional plan .xlsx to a new key, then inserts the version row; a version is never replaced.
 *
 * The tables are newer than src/integrations/supabase/types.ts, so the client is used untyped here and the
 * rows are typed below.
 */
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { supabase } from '@/integrations/supabase/client';
import { uploadBlueprintFile } from '@/lib/blueprintFile';
import { loadBlueprint } from '@/lib/blueprints/registry';
import type { BlueprintGroup, IndexEntry } from '@/lib/blueprints/content';

// eslint-disable-next-line @typescript-eslint/no-explicit-any
const db = supabase as any;

export const BLUEPRINTS_KEY = ['blueprints'] as const;
export const FILE_MAX_BYTES = 25 * 1024 * 1024;
export const VERSION_SHAPE = /^[0-9]+\.[0-9]+(\.[0-9]+)?$/;

export type TabStatus = 'ready' | 'segera';
export const TAB_STATUSES: readonly TabStatus[] = ['ready', 'segera'];
export type StatusField = 'process_status' | 'plan_status' | 'contribution_status';
export const STATUS_FIELDS: readonly { field: StatusField; label: string }[] = [
  { field: 'process_status', label: 'Process' },
  { field: 'plan_status', label: 'Plan' },
  { field: 'contribution_status', label: 'Kontribusi' },
];

export interface ModuleRef {
  id: string;
  slug: string;
  title: string;
  track_slug: string;
  sort_order: number;
}

export interface BlueprintChecks {
  no_client_data: boolean;
  verify_financial_model: boolean;
}

export interface BlueprintVersion {
  id: string;
  code: string;
  version: string;
  content_sha256: string;
  xlsx_r2_path: string | null;
  changelog: string | null;
  checks: Partial<BlueprintChecks>;
  published_at: string;
}

export interface BlueprintRow {
  code: string;
  name_id: string;
  name_en: string;
  group: BlueprintGroup;
  stage_count: number;
  idx_ic_codes: string[];
  process_status: TabStatus;
  plan_status: TabStatus;
  contribution_status: TabStatus;
  published: boolean;
  current_version: string | null;
  created_at: string;
  updated_at: string;
  /** Newest first. */
  blueprint_versions: BlueprintVersion[];
  /** Present on the admin's and the single-row reads. */
  blueprint_modules?: { module_id: string }[];
}

/** A published blueprint linked to a module (the module page's "Blueprint:" line). */
export interface ModuleBlueprint {
  code: string;
  name_id: string;
  name_en: string;
  published: boolean;
  current_version: string | null;
}

/** The two attestations, worded as the form shows them. */
export const CHECK_LABELS: Record<keyof BlueprintChecks, string> = {
  no_client_data: 'This blueprint contains no SAMB Group or client data (names, figures, structures); BMG and kasus files were excluded.',
  verify_financial_model: 'The business plan passed verify-financial-model (formula coverage, tie-outs, checks = 0, no hard-coded outputs).',
};

/** Both attestations as JSON true: the same containment the server's gate checks. */
export const isAttested = (checks: Partial<BlueprintChecks> | null | undefined) =>
  checks?.no_client_data === true && checks?.verify_financial_model === true;

/** "T4 · Driver-Based Forecasting and Business Model Mapping": the track's code from the module slug, then the title. */
export const moduleLabel = (m: Pick<ModuleRef, 'slug' | 'title'>) => `${m.slug.split('-')[0].toUpperCase()} · ${m.title}`;

/** Newest first. */
export const byNewest = (versions: BlueprintVersion[]) =>
  [...versions].sort((a, b) => (a.published_at < b.published_at ? 1 : a.published_at > b.published_at ? -1 : 0));

/** The file name a version downloads as: the last part of its key. */
export const versionFileName = (v: Pick<BlueprintVersion, 'xlsx_r2_path'>) => v.xlsx_r2_path?.split('/').pop() ?? null;

const DATE = new Intl.DateTimeFormat('en-GB', { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' });
/** "16 Dec 2026" */
export const formatDate = (iso: string) => DATE.format(new Date(iso));

const withNewest = (rows: unknown): BlueprintRow[] =>
  ((rows ?? []) as BlueprintRow[]).map((b) => ({ ...b, blueprint_versions: byNewest(b.blueprint_versions ?? []) }));

/**
 * What a reader is shown: RLS already returns readers published blueprints and attested versions only; the
 * admin also gets drafts and unattested versions, so the same predicate is applied here and the admin sees
 * the public pages as a reader does.
 */
export function forReaders(rows: unknown): BlueprintRow[] {
  return withNewest(rows)
    .filter((b) => b.published === true)
    .map((b) => ({ ...b, blueprint_versions: b.blueprint_versions.filter((v) => isAttested(v.checks)) }));
}

/** Published blueprints linked to the module, in code order. */
export function moduleBlueprintsFor(rows: unknown, moduleId: string): ModuleBlueprint[] {
  return ((rows ?? []) as (ModuleBlueprint & { blueprint_modules?: { module_id: string }[] })[])
    .filter((b) => b.published === true && (b.blueprint_modules ?? []).some((m) => m.module_id === moduleId))
    .map(({ code, name_id, name_en, published, current_version }) => ({ code, name_id, name_en, published, current_version }))
    .sort((a, b) => a.code.localeCompare(b.code));
}

/**
 * Published blueprints, each with its attested versions newest first (the index and the landing's card 06).
 * A failed read is the query's error state; nothing here throws during render.
 */
export const usePublishedBlueprints = () =>
  useQuery({
    queryKey: [...BLUEPRINTS_KEY, 'published'],
    staleTime: 5 * 60_000,
    queryFn: async (): Promise<BlueprintRow[]> => {
      const { data, error } = await db.from('blueprints').select('*, blueprint_versions(*)').eq('published', true).order('code');
      if (error) throw error;
      return forReaders(data);
    },
  });

/** One blueprint's row as RLS shows it to the caller (null when hidden or not registered). */
export const useBlueprintRow = (code: string | undefined) =>
  useQuery({
    queryKey: [...BLUEPRINTS_KEY, 'row', code],
    enabled: !!code,
    staleTime: 5 * 60_000,
    queryFn: async (): Promise<BlueprintRow | null> => {
      const { data, error } = await db
        .from('blueprints')
        .select('*, blueprint_versions(*), blueprint_modules(module_id)')
        .eq('code', code)
        .maybeSingle();
      if (error) throw error;
      return data ? withNewest([data])[0] : null;
    },
  });

/** Every registered blueprint, drafts included (the admin page; RLS returns them to the admin only). */
export const useAdminBlueprints = () =>
  useQuery({
    queryKey: [...BLUEPRINTS_KEY, 'admin'],
    queryFn: async (): Promise<BlueprintRow[]> => {
      const { data, error } = await db.from('blueprints').select('*, blueprint_versions(*), blueprint_modules(module_id)').order('code');
      if (error) throw error;
      return withNewest(data);
    },
  });

/** The published blueprints linked to one Finance module (the module page's "Blueprint:" line). */
export const useModuleBlueprints = (moduleId: string | undefined) =>
  useQuery({
    queryKey: [...BLUEPRINTS_KEY, 'module', moduleId],
    enabled: !!moduleId,
    staleTime: 5 * 60_000,
    queryFn: async (): Promise<ModuleBlueprint[]> => {
      const { data, error } = await db
        .from('blueprints')
        .select('code, name_id, name_en, published, current_version, blueprint_modules!inner(module_id)')
        .eq('published', true)
        .eq('blueprint_modules.module_id', moduleId)
        .order('code');
      if (error) throw error;
      return moduleBlueprintsFor(data, moduleId!);
    },
  });

/** The Finance modules a blueprint can be linked to, in track then module order. */
export const useFinanceModuleOptions = () =>
  useQuery({
    queryKey: ['finance-modules', 'options'],
    staleTime: 10 * 60_000,
    queryFn: async (): Promise<ModuleRef[]> => {
      const { data, error } = await db.from('finance_modules').select('id, slug, title, track_slug, sort_order');
      if (error) throw error;
      return ((data ?? []) as ModuleRef[]).sort(
        (a, b) => a.slug.split('-')[0].localeCompare(b.slug.split('-')[0]) || a.sort_order - b.sort_order,
      );
    },
  });

// ── Refusals ───────────────────────────────────────────────────────────────────

interface DbError {
  message?: string;
  code?: string;
  details?: string | null;
  hint?: string | null;
}

/** The server's refusals by the constraint name its message starts with (the migration's header lists them). */
const REFUSALS: [string, string][] = [
  ['blueprints_publish_checks', 'The server refused to publish: the chosen version does not carry both checks (no client data, verify-financial-model).'],
  ['blueprints_current_version_exists', 'The server refused: that version does not exist for this blueprint.'],
  ['blueprints_code_fixed', 'The server refused: a blueprint with a version keeps its code.'],
  ['blueprint_versions_path_matches', 'The server refused the file path: it must sit under blueprints/<code>/<version>/.'],
  ['blueprint_versions_insert_only', 'A version is never changed or deleted; add a new version instead.'],
];

/** A database refusal in a sentence. */
export function refusalMessage(error: DbError | null | undefined, fallback = 'The blueprint could not be saved.'): string {
  const text = [error?.message, error?.details, error?.hint].filter(Boolean).join(' ');
  for (const [name, sentence] of REFUSALS) if (text.includes(name)) return sentence;
  if (error?.code === '23505') return 'That version already exists for this blueprint; a new version needs a new number.';
  if (error?.code === '42501') return 'Only the site owner can change blueprints.';
  return error?.message || fallback;
}

const refusal = (error: DbError | null | undefined, fallback?: string) => new Error(refusalMessage(error, fallback));

// ── Content hash ─────────────────────────────────────────────────────────────

/**
 * SHA-256 (hex) of the content as committed: the build writes JSON.stringify(content, null, 2) + '\n', so
 * the parsed JSON serialised the same way is the file's bytes.
 */
export async function contentSha256(content: unknown): Promise<string> {
  const bytes = new TextEncoder().encode(JSON.stringify(content, null, 2) + '\n');
  const digest = await crypto.subtle.digest('SHA-256', bytes);
  return [...new Uint8Array(digest)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

export const NO_CONTENT_MESSAGE = (code: string) =>
  `${code} has no content in src/content/blueprints/ yet; run npm run build:blueprints and deploy before adding a version.`;

// ── The add-version form's rules ───────────────────────────────────────────────

export interface VersionDraft {
  version: string;
  changelog: string;
  file: File | null;
  checks: BlueprintChecks;
}

export type VersionErrors = Partial<Record<'version' | 'file', string>>;

/** The form's rules, the same the database checks; the two checkboxes are the gate on top of them. */
export function versionErrors(d: VersionDraft, takenVersions: string[]): VersionErrors {
  const e: VersionErrors = {};
  if (!VERSION_SHAPE.test(d.version)) e.version = 'MAJOR.MINOR or MAJOR.MINOR.PATCH, e.g. 1.0.';
  else if (takenVersions.includes(d.version)) e.version = `Version ${d.version} already exists; a new version needs a new number.`;
  if (d.file) {
    if (!/\.xlsx$/i.test(d.file.name)) e.file = 'An .xlsx file.';
    else if (d.file.size > FILE_MAX_BYTES) e.file = 'At most 25 MB.';
    else if (d.file.size === 0) e.file = 'The file is empty.';
  }
  return e;
}

export const checksTicked = (c: BlueprintChecks) => c.no_client_data && c.verify_financial_model;
export const canAddVersion = (d: VersionDraft, errors: VersionErrors) => Object.keys(errors).length === 0 && checksTicked(d.checks);

// ── Mutations ────────────────────────────────────────────────────────────────

/** The row an index entry registers as: names, group and stage count from the build's index. */
export const rowFromEntry = (e: IndexEntry) => ({
  code: e.code,
  name_id: e.nameId,
  name_en: e.nameEn ?? '',
  group: e.group,
  stage_count: e.stageCount,
});

/** Registers a code from the content index, or refreshes its names, group and stage count. */
export const useRegisterBlueprint = () => {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: async (entry: IndexEntry) => {
      const { error } = await db.from('blueprints').upsert(rowFromEntry(entry), { onConflict: 'code' });
      if (error) throw refusal(error, `${entry.code} could not be registered.`);
    },
    onSettled: () => qc.invalidateQueries({ queryKey: BLUEPRINTS_KEY }),
  });
};

export const useSetStatuses = () => {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: async ({ code, ...statuses }: { code: string } & Partial<Record<StatusField, TabStatus>>) => {
      const { error } = await db.from('blueprints').update(statuses).eq('code', code);
      if (error) throw refusal(error, 'The status could not be saved.');
    },
    onSettled: () => qc.invalidateQueries({ queryKey: BLUEPRINTS_KEY }),
  });
};

/**
 * Adds one version: hashes the committed content, uploads the plan file when there is one (to a new key;
 * blueprint-file refuses a key that exists), then inserts the version row with both attestations.
 */
export const useAddBlueprintVersion = () => {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: async ({ code, draft }: { code: string; draft: VersionDraft }): Promise<BlueprintVersion> => {
      if (!checksTicked(draft.checks)) throw new Error('Both checks must be ticked before a version is added.');
      const content = await loadBlueprint(code);
      if (!content) throw new Error(NO_CONTENT_MESSAGE(code));
      const content_sha256 = await contentSha256(content);
      const xlsx_r2_path = draft.file ? await uploadBlueprintFile(code, draft.version, draft.file) : null;
      const { data, error } = await db
        .from('blueprint_versions')
        .insert({
          code,
          version: draft.version,
          content_sha256,
          xlsx_r2_path,
          changelog: draft.changelog.trim() || null,
          checks: { no_client_data: draft.checks.no_client_data, verify_financial_model: draft.checks.verify_financial_model },
        })
        .select('*')
        .single();
      if (error) throw refusal(error, 'The version could not be added.');
      return data as BlueprintVersion;
    },
    onSettled: () => qc.invalidateQueries({ queryKey: BLUEPRINTS_KEY }),
  });
};

/** Publishes at a version: current_version and published together, so the server's gate sees both. */
export const usePublishBlueprint = () => {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: async ({ code, version }: { code: string; version: string }) => {
      const { error } = await db.from('blueprints').update({ current_version: version, published: true }).eq('code', code);
      if (error) throw refusal(error, 'The blueprint could not be published.');
    },
    onSettled: () => qc.invalidateQueries({ queryKey: BLUEPRINTS_KEY }),
  });
};

/** Unpublishes; current_version stays, so publishing again is one click. */
export const useUnpublishBlueprint = () => {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: async (code: string) => {
      const { error } = await db.from('blueprints').update({ published: false }).eq('code', code);
      if (error) throw refusal(error, 'The blueprint could not be unpublished.');
    },
    onSettled: () => qc.invalidateQueries({ queryKey: BLUEPRINTS_KEY }),
  });
};

/** Sets the modules a blueprint is linked to: removes the ones dropped, adds the new ones. */
export const useSetBlueprintModules = () => {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: async ({ code, previous, next }: { code: string; previous: string[]; next: string[] }) => {
      const removed = previous.filter((id) => !next.includes(id));
      const added = next.filter((id) => !previous.includes(id));
      if (removed.length) {
        const { error } = await db.from('blueprint_modules').delete().eq('blueprint_code', code).in('module_id', removed);
        if (error) throw refusal(error, 'The module links could not be saved.');
      }
      if (added.length) {
        const { error } = await db.from('blueprint_modules').insert(added.map((module_id) => ({ blueprint_code: code, module_id })));
        if (error) throw refusal(error, 'The module links could not be saved.');
      }
    },
    onSettled: () => {
      qc.invalidateQueries({ queryKey: BLUEPRINTS_KEY });
    },
  });
};
