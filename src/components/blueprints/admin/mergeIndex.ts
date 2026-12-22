/**
 * The admin table's rows: every entry of the content index (src/content/blueprints/index.json), each with
 * its database row when the code is registered, then any registered code the index no longer has. Before
 * the first build the index is empty and the table shows only registered rows.
 */
import type { IndexEntry } from '@/lib/blueprints/content';
import type { BlueprintRow } from '@/hooks/queries/useBlueprints';

export interface AdminLine {
  code: string;
  entry: IndexEntry | null;
  row: BlueprintRow | null;
}

export function mergeIndex(entries: IndexEntry[], rows: BlueprintRow[]): AdminLine[] {
  const byCode = new Map(rows.map((r) => [r.code, r]));
  const lines: AdminLine[] = entries.map((entry) => ({ code: entry.code, entry, row: byCode.get(entry.code) ?? null }));
  const listed = new Set(entries.map((e) => e.code));
  for (const row of rows) if (!listed.has(row.code)) lines.push({ code: row.code, entry: null, row });
  return lines;
}
