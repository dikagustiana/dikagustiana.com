/**
 * Download .xlsx, the model page's one primary action (brief §5.3, §5.7). The
 * export module, and ExcelJS inside it, load only when the button is pressed.
 * The button itself is WorkbookDownload, which another workbook uses with its
 * own export and words.
 */
import { COPY } from '@/lib/finance-in-action/copy';
import type { ModelView } from './useModelView';
import { WorkbookDownload } from './WorkbookDownload';

const LABELS = { idle: COPY.download, busy: COPY.downloading, failed: 'The workbook could not be built in this browser.' };

export function DownloadButton({ view }: { view: ModelView }) {
  return (
    <WorkbookDownload
      labels={LABELS}
      build={async () => {
        const { downloadWorkbook } = await import('@/lib/finance-in-action/export/xlsx');
        await downloadWorkbook({ pkg: view.pkg, wb: view.wb, values: view.values, edits: view.edits });
      }}
    />
  );
}
