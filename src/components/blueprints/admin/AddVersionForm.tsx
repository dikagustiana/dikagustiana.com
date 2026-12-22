/**
 * Adding a blueprint version from /admin/blueprints (docs/prd/industry-blueprints §8): Version, Changelog, the
 * business plan .xlsx (optional, at most 25 MB) and the two attestations. Add stays disabled until the fields
 * pass and both boxes are ticked. The version records the SHA-256 of the committed content JSON, so a code
 * with no content cannot have a version. The database checks the attestations again when the blueprint is
 * published (blueprints_publish_checks).
 */
import { useId, useState, type ReactNode } from 'react';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Textarea } from '@/components/ui/textarea';
import { useToast } from '@/hooks/use-toast';
import {
  CHECK_LABELS,
  NO_CONTENT_MESSAGE,
  canAddVersion,
  checksTicked,
  useAddBlueprintVersion,
  versionErrors,
  type BlueprintChecks,
  type VersionDraft,
} from '@/hooks/queries/useBlueprints';

const EMPTY: VersionDraft = {
  version: '',
  changelog: '',
  file: null,
  // Every version is attested afresh: the boxes start unticked every time.
  checks: { no_client_data: false, verify_financial_model: false },
};

function Field({ id, label, error, hint, children }: { id: string; label: string; error?: string; hint?: string; children: ReactNode }) {
  return (
    <div className="space-y-1.5">
      <Label htmlFor={id}>{label}</Label>
      {children}
      {hint && !error && <p className="text-xs text-muted-foreground">{hint}</p>}
      {error && <p className="text-xs text-destructive">{error}</p>}
    </div>
  );
}

interface AddVersionFormProps {
  code: string;
  /** Versions this code already has, so a clash shows before the database refuses it. */
  takenVersions: string[];
  /** True when src/content/blueprints/<code>.json exists. */
  hasContent: boolean;
  onDone?: () => void;
}

/** Mount with a key per code and per added version, so the next version starts from a clean form. */
export function AddVersionForm({ code, takenVersions, hasContent, onDone }: AddVersionFormProps) {
  const id = useId();
  const [d, setD] = useState<VersionDraft>(EMPTY);
  const [touched, setTouched] = useState<Record<string, boolean>>({});
  const add = useAddBlueprintVersion();
  const { toast } = useToast();

  const errors = versionErrors(d, takenVersions);
  const ready = hasContent && canAddVersion(d, errors);
  const set = (patch: Partial<VersionDraft>) => setD((prev) => ({ ...prev, ...patch }));
  const shown = (k: keyof typeof errors) => (touched[k] ? errors[k] : undefined);
  const tick = (k: keyof BlueprintChecks, v: boolean) => set({ checks: { ...d.checks, [k]: v } });

  if (!hasContent) {
    return (
      <p className="rounded-md border border-border p-4 text-sm text-muted-foreground" data-no-content>
        {NO_CONTENT_MESSAGE(code)}
      </p>
    );
  }

  return (
    <form
      className="space-y-4"
      aria-label={`Add a version of ${code}`}
      onSubmit={(e) => {
        e.preventDefault();
        if (!ready) return;
        add.mutate(
          { code, draft: d },
          {
            onSuccess: (v) => {
              toast({ title: 'Version added', description: `${code} v${v.version}. Publish it to make it current.` });
              setD(EMPTY);
              setTouched({});
              onDone?.();
            },
          },
        );
      }}
    >
      <div className="grid gap-4 sm:grid-cols-[10rem_minmax(0,1fr)]">
        <Field
          id={`${id}-version`}
          label="Version"
          error={shown('version')}
          hint={takenVersions.length ? `Existing: ${takenVersions.join(', ')}.` : 'MAJOR.MINOR or MAJOR.MINOR.PATCH, e.g. 1.0.'}
        >
          <Input
            id={`${id}-version`}
            value={d.version}
            placeholder="1.0"
            onBlur={() => setTouched((t) => ({ ...t, version: true }))}
            onChange={(e) => set({ version: e.target.value.trim() })}
          />
        </Field>
        <Field id={`${id}-changelog`} label="Changelog">
          <Textarea id={`${id}-changelog`} value={d.changelog} rows={2} onChange={(e) => set({ changelog: e.target.value })} />
        </Field>
      </div>
      <Field id={`${id}-file`} label="Business plan file" error={shown('file')} hint="Optional. .xlsx only, at most 25 MB.">
        <Input
          id={`${id}-file`}
          type="file"
          accept=".xlsx,application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
          onChange={(e) => {
            setTouched((t) => ({ ...t, file: true }));
            set({ file: e.target.files?.[0] ?? null });
          }}
        />
      </Field>

      <fieldset className="space-y-3 rounded-md border border-border p-4">
        <legend className="px-1 text-sm font-medium">Before adding</legend>
        {(Object.keys(CHECK_LABELS) as (keyof BlueprintChecks)[]).map((k) => (
          <label key={k} className="flex items-start gap-3 text-sm">
            <input type="checkbox" className="mt-0.5 h-4 w-4" checked={d.checks[k]} onChange={(e) => tick(k, e.target.checked)} />
            <span>{CHECK_LABELS[k]}</span>
          </label>
        ))}
      </fieldset>

      {add.isError && (
        <p role="alert" className="text-sm text-destructive">
          {add.error instanceof Error ? add.error.message : 'The version could not be added.'}
        </p>
      )}
      <div className="flex items-center gap-3">
        <Button type="submit" disabled={!ready || add.isPending}>
          {add.isPending ? 'Adding…' : 'Add version'}
        </Button>
        {!checksTicked(d.checks) && <span className="text-xs text-muted-foreground">Add is enabled once both boxes are ticked.</span>}
      </div>
    </form>
  );
}
