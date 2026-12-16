/**
 * Publish a blueprint at a chosen version, or unpublish it. The choice lists every version; one without both
 * attestations is marked, and the server refuses it (blueprints_publish_checks), whose refusal is shown here
 * in a sentence. Publishing while published moves current_version to the chosen version.
 */
import { useId, useState } from 'react';
import { Button } from '@/components/ui/button';
import { Label } from '@/components/ui/label';
import { isAttested, usePublishBlueprint, useUnpublishBlueprint, type BlueprintRow } from '@/hooks/queries/useBlueprints';

const SELECT_CLASS =
  'flex h-9 rounded-md border border-input bg-background px-3 py-1 text-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring';

export function PublishControls({ row }: { row: BlueprintRow }) {
  const id = useId();
  const versions = row.blueprint_versions;
  const fallback = row.current_version ?? versions.find((v) => isAttested(v.checks))?.version ?? versions[0]?.version ?? '';
  const [choice, setChoice] = useState(fallback);
  const publish = usePublishBlueprint();
  const unpublish = useUnpublishBlueprint();
  const error = publish.error ?? unpublish.error;

  if (versions.length === 0) {
    return <p className="text-sm text-muted-foreground">Add a version before publishing.</p>;
  }
  const same = row.published && choice === row.current_version;

  return (
    <div className="space-y-2">
      <div className="flex flex-wrap items-end gap-3">
        <div className="space-y-1.5">
          <Label htmlFor={`${id}-version`}>Publish version</Label>
          <select id={`${id}-version`} className={SELECT_CLASS} value={choice} onChange={(e) => setChoice(e.target.value)}>
            {versions.map((v) => (
              <option key={v.id} value={v.version}>
                v{v.version}
                {isAttested(v.checks) ? '' : ' (checks missing)'}
              </option>
            ))}
          </select>
        </div>
        <Button
          type="button"
          size="sm"
          disabled={!choice || same || publish.isPending}
          onClick={() => {
            unpublish.reset();
            publish.mutate({ code: row.code, version: choice });
          }}
        >
          {publish.isPending ? 'Publishing…' : row.published ? `Make v${choice} current` : `Publish v${choice}`}
        </Button>
        {row.published && (
          <Button
            type="button"
            size="sm"
            variant="outline"
            disabled={unpublish.isPending}
            onClick={() => {
              publish.reset();
              unpublish.mutate(row.code);
            }}
          >
            {unpublish.isPending ? 'Unpublishing…' : 'Unpublish'}
          </Button>
        )}
      </div>
      {error && (
        <p role="alert" className="text-sm text-destructive">
          {error instanceof Error ? error.message : 'The change could not be saved.'}
        </p>
      )}
    </div>
  );
}
