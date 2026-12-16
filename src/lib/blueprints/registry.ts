/**
 * Where the pages find a blueprint's content: the JSON the build script
 * writes into src/content/blueprints/ (index.json eagerly, one <code>.json
 * per blueprint on demand) and the business-plan specs in
 * src/content/blueprints/plans/<code>.ts.
 *
 * Globs rather than imports, so a code without a file is simply absent:
 * nothing here fails to build before the Factory build has run.
 */
import { CODE_SHAPE, type Blueprint, type BlueprintIndex, type IndexEntry } from './content';
import type { PlanDefinition } from './plan/types';

const indexFiles = import.meta.glob<BlueprintIndex>('/src/content/blueprints/index.json', { eager: true, import: 'default' });
const contentFiles = import.meta.glob<Blueprint>('/src/content/blueprints/*.json', { import: 'default' });
const planFiles = import.meta.glob<PlanDefinition>('/src/content/blueprints/plans/*.ts', { import: 'default' });

const codeOfPath = (path: string): string => path.split('/').pop()!.replace(/\.(json|ts)$/, '');

/** The committed index, or null before the first build. */
export const BLUEPRINT_INDEX: BlueprintIndex | null = Object.values(indexFiles)[0] ?? null;

export const indexEntries = (): IndexEntry[] => BLUEPRINT_INDEX?.entries ?? [];

export const entryOf = (code: string): IndexEntry | undefined => indexEntries().find((e) => e.code === code);

const contentByCode = new Map(
  Object.entries(contentFiles)
    .filter(([path]) => CODE_SHAPE.test(codeOfPath(path)))
    .map(([path, load]) => [codeOfPath(path), load] as const),
);

/** True when src/content/blueprints/<code>.json exists. */
export const hasContent = (code: string): boolean => contentByCode.has(code);

/** The blueprint's content, or null when it has none. */
export async function loadBlueprint(code: string): Promise<Blueprint | null> {
  const load = contentByCode.get(code);
  return load ? load() : null;
}

const planByCode = new Map(
  Object.entries(planFiles)
    .filter(([path]) => CODE_SHAPE.test(codeOfPath(path)))
    .map(([path, load]) => [codeOfPath(path), load] as const),
);
const planCodes = new Set(planByCode.keys());

/** The business-plan spec, or null when the code has none. */
export async function loadPlan(code: string): Promise<PlanDefinition | null> {
  const load = planByCode.get(code);
  return load ? load() : null;
}

/** True when a business-plan spec exists for the code. */
export const hasPlan = (code: string): boolean => planCodes.has(code);

export const PLAN_CODES: readonly string[] = [...planCodes].sort();
