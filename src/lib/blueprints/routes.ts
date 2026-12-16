/** Industry Blueprints addresses (docs/prd/industry-blueprints/README.md §4, §5). */

export const BLUEPRINTS_PATH = '/finance/blueprints';
/** The retired Toolkits address; it redirects here. */
export const LEGACY_TOOLKITS_PATH = '/finance/toolkits';
export const ADMIN_BLUEPRINTS_PATH = '/admin/blueprints';

export const TABS = ['process', 'plan', 'kontribusi'] as const;
export type BlueprintTab = (typeof TABS)[number];

export const isTab = (v: string | null | undefined): v is BlueprintTab => !!v && (TABS as readonly string[]).includes(v);

export interface DetailState {
  tab?: BlueprintTab;
  /** E2 */
  stage?: string;
  /** E2.1 */
  step?: string;
  /** Business plan sheet id: sum, md, as, inv. */
  sheet?: string;
  /** Business plan cell on that sheet: C17. */
  cell?: string;
}

const ORDER: (keyof DetailState)[] = ['tab', 'stage', 'step', 'sheet', 'cell'];

/** The query string of a detail state, parts in a fixed order; omitted parts are left out. */
export function detailQuery(state: DetailState): string {
  const q = new URLSearchParams();
  for (const k of ORDER) {
    const v = state[k];
    if (v) q.set(k, v);
  }
  return q.toString();
}

/** /finance/blueprints/PRD-06?tab=process&stage=E2&step=E2.1 */
export function blueprintPath(code: string, state: DetailState = {}): string {
  const s = detailQuery(state);
  return `${BLUEPRINTS_PATH}/${code}${s ? `?${s}` : ''}`;
}

/** The detail state a query string names; an unknown tab is dropped. */
export function readDetailState(params: URLSearchParams): DetailState {
  const tab = params.get('tab');
  const pick = (k: string) => params.get(k) || undefined;
  return { tab: isTab(tab) ? tab : undefined, stage: pick('stage'), step: pick('step'), sheet: pick('sheet'), cell: pick('cell') };
}
