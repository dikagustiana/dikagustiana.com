/**
 * A blueprint's versions, newest first: version, date, changelog, the two attestations as recorded, and the
 * plan file through a signed download (blueprint-file). Versions are never edited here or anywhere.
 */
import { useState } from 'react';
import { Download } from 'lucide-react';
import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { signedBlueprintUrl } from '@/lib/blueprintFile';
import { formatDate, isAttested, versionFileName, type BlueprintVersion } from '@/hooks/queries/useBlueprints';

function FileLink({ code, version }: { code: string; version: BlueprintVersion }) {
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const name = versionFileName(version);
  if (!name) return <span className="text-xs text-muted-foreground">No plan file</span>;
  const go = async () => {
    setBusy(true);
    setError(null);
    const r = await signedBlueprintUrl(code, version.version);
    setBusy(false);
    if (r.ok) window.location.assign(r.url);
    else setError(r.message);
  };
  return (
    <span className="inline-flex flex-col items-start gap-1">
      <Button type="button" variant="link" size="sm" className="h-auto p-0" onClick={go} disabled={busy}>
        <Download className="mr-1 h-3.5 w-3.5" aria-hidden />
        {name}
      </Button>
      {error && (
        <span role="alert" className="text-xs text-destructive">
          {error}
        </span>
      )}
    </span>
  );
}

const yesNo = (v: unknown) => (v === true ? 'yes' : 'no');

export function VersionHistory({ code, versions, current }: { code: string; versions: BlueprintVersion[]; current: string | null }) {
  if (versions.length === 0) return <p className="text-sm italic text-muted-foreground">No version yet.</p>;
  return (
    <ul className="divide-y divide-border border-y border-border" aria-label={`${code} versions`}>
      {versions.map((v) => (
        <li key={v.id} className="flex flex-wrap items-start justify-between gap-3 py-2 text-sm" data-version={v.version}>
          <div className="min-w-0 space-y-0.5">
            <div className="flex flex-wrap items-center gap-2">
              <p className="font-medium">
                v{v.version} <span className="font-normal text-muted-foreground">· {formatDate(v.published_at)}</span>
              </p>
              {v.version === current && <Badge variant="outline">current</Badge>}
            </div>
            {v.changelog && <p className="text-muted-foreground">{v.changelog}</p>}
            <p className={`text-xs ${isAttested(v.checks) ? 'text-muted-foreground' : 'text-destructive'}`}>
              No client data: {yesNo(v.checks?.no_client_data)} · verify-financial-model: {yesNo(v.checks?.verify_financial_model)}
            </p>
            <p className="font-mono text-[11px] text-muted-foreground" title="SHA-256 of the committed content JSON">
              content {v.content_sha256.slice(0, 12)}
            </p>
          </div>
          <FileLink code={code} version={v} />
        </li>
      ))}
    </ul>
  );
}
