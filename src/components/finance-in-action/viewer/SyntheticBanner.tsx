/** The preview's standing label: SYNTHETIC figures are on screen (constraint 3). */
import { FlaskConical } from 'lucide-react';

/*
 * The preview's words live here and not in COPY: COPY reaches every page that
 * draws the model grid (an Industry Blueprint's business plan included), and
 * a build without the preview flag must not carry the marker anywhere
 * (scripts/assert-no-synthetic.mjs).
 */
const SYNTHETIC_BANNER =
  'Preview build. Companies marked SYNTHETIC are invented, in round numbers, to exercise the viewer; no company and no filing stands behind their figures. The real companies listed are planned, with nothing built yet.';
const SYNTHETIC_BADGE = 'SYNTHETIC';

export function SyntheticBanner({ text = SYNTHETIC_BANNER }: { text?: string }) {
  return (
    <div role="note" className="mb-6 flex items-start gap-3 rounded-md border border-dashed border-foreground/40 bg-muted/60 px-4 py-3 text-sm text-foreground">
      <FlaskConical className="mt-0.5 h-4 w-4 shrink-0" aria-hidden="true" />
      <p>{text}</p>
    </div>
  );
}

export function SyntheticBadge() {
  return (
    <span className="inline-flex items-center rounded border border-dashed border-foreground/50 px-1.5 py-0.5 text-[10px] font-semibold uppercase tracking-wider text-foreground">
      {SYNTHETIC_BADGE}
    </span>
  );
}
