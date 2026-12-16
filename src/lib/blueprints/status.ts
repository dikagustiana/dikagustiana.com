/**
 * What a card says about a blueprint: whether it opens, and the three badges
 * (docs/prd/industry-blueprints/README.md §4).
 *
 * A blueprint opens only when its row in public.blueprints is published. The
 * badges come from that row when the reader can see it; otherwise from what
 * the repo holds: a business-plan spec (src/content/blueprints/plans/) and
 * per-product contribution figures (src/content/blueprints/contribution/).
 * Process is always there: every code comes from Flowchart Factory.
 */
import { hasPlan } from './registry';
import { hasProductContribution } from './contribution';

export type Readiness = 'ready' | 'segera';

/** The columns of a published row this module reads. */
export interface StatusRow {
  code: string;
  published: boolean;
  plan_status: Readiness;
  contribution_status: Readiness;
}

export interface CardStatus {
  linked: boolean;
  plan: Readiness;
  kontribusi: Readiness;
}

export function cardStatus(code: string, row: StatusRow | undefined): CardStatus {
  if (row) return { linked: row.published, plan: row.plan_status, kontribusi: row.contribution_status };
  return { linked: false, plan: hasPlan(code) ? 'ready' : 'segera', kontribusi: hasProductContribution(code) ? 'ready' : 'segera' };
}
