/**
 * The Finance modules whose page shows a "Blueprint:" line for this blueprint (once it is published): a
 * checkbox per module, saved together.
 */
import { useMemo, useState } from 'react';
import { Button } from '@/components/ui/button';
import { moduleLabel, useSetBlueprintModules, type BlueprintRow, type ModuleRef } from '@/hooks/queries/useBlueprints';

export function ModuleLinks({ row, modules }: { row: BlueprintRow; modules: ModuleRef[] }) {
  const previous = useMemo(() => (row.blueprint_modules ?? []).map((m) => m.module_id), [row.blueprint_modules]);
  const [chosen, setChosen] = useState<string[]>(previous);
  const save = useSetBlueprintModules();
  const changed = chosen.length !== previous.length || chosen.some((id) => !previous.includes(id));

  if (modules.length === 0) return <p className="text-sm text-muted-foreground">No Finance module to link.</p>;

  return (
    <div className="space-y-2">
      <fieldset className="max-h-56 overflow-y-auto rounded-md border border-border p-3">
        <legend className="px-1 text-sm font-medium">Linked Finance modules</legend>
        <div className="grid gap-1.5 sm:grid-cols-2">
          {modules.map((m) => (
            <label key={m.id} className="flex items-start gap-2 text-sm">
              <input
                type="checkbox"
                className="mt-0.5 h-4 w-4"
                checked={chosen.includes(m.id)}
                onChange={(e) => setChosen((c) => (e.target.checked ? [...c, m.id] : c.filter((x) => x !== m.id)))}
              />
              <span>{moduleLabel(m)}</span>
            </label>
          ))}
        </div>
      </fieldset>
      <div className="flex items-center gap-3">
        <Button
          type="button"
          size="sm"
          variant="outline"
          disabled={!changed || save.isPending}
          onClick={() => save.mutate({ code: row.code, previous, next: chosen })}
        >
          {save.isPending ? 'Saving…' : 'Save module links'}
        </Button>
        {save.isError && (
          <span role="alert" className="text-sm text-destructive">
            {save.error instanceof Error ? save.error.message : 'The links could not be saved.'}
          </span>
        )}
      </div>
    </div>
  );
}
