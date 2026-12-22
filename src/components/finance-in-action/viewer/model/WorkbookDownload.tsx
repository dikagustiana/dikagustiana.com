/**
 * The Download .xlsx button without a workbook of its own: the caller passes
 * `build`, which loads its export module (and ExcelJS inside it) only when
 * the button is pressed, and the button's words. The model page's
 * DownloadButton is this button over the Finance in Action export; an
 * Industry Blueprint's business plan uses it over its own.
 *
 * Kept apart from DownloadButton on purpose: a page that imports only this
 * file does not reach the Finance in Action export, so a build without the
 * Finance in Action flags carries none of its labels (assert-no-synthetic).
 */
import { useState } from 'react';
import { Download } from 'lucide-react';
import { Button } from '@/components/ui/button';

export interface DownloadLabels {
  idle: string;
  busy: string;
  failed: string;
}

export function WorkbookDownload({ build, labels }: { build: () => Promise<void>; labels: DownloadLabels }) {
  const [state, setState] = useState<'idle' | 'busy' | 'failed'>('idle');
  const onClick = async () => {
    setState('busy');
    try {
      await build();
      setState('idle');
    } catch {
      setState('failed');
    }
  };
  return (
    <span className="relative inline-flex">
      <Button type="button" onClick={onClick} disabled={state === 'busy'} className="h-11">
        <Download aria-hidden="true" />
        {state === 'busy' ? labels.busy : labels.idle}
      </Button>
      <span role="status" className="absolute right-0 top-full z-10 mt-1 w-max max-w-[16rem] text-right text-xs text-destructive">
        {state === 'failed' ? labels.failed : ''}
      </span>
    </span>
  );
}
