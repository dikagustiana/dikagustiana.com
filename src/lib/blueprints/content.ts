/**
 * Industry Blueprints: the shape of the content the build script writes
 * (scripts/blueprints/build.ts → src/content/blueprints/<code>.json and
 * index.json) and the pages read. docs/prd/industry-blueprints/README.md §3.
 *
 * Everything here is the owner's Flowchart Factory content, reduced to plain
 * text and geometry: no HTML, no invented values. A part the build could not
 * read is null, and src/content/blueprints/_build-report.md says why.
 *
 * Geometry is in the drawio page's own units (pixels at 100%), shifted so the
 * page's top-left content corner is 0,0. The pages draw it as it is, with the
 * site's colours; nothing is re-laid out.
 *
 * This module is imported by the build script under plain Node
 * (--experimental-strip-types or tsx), so it holds only erasable TypeScript
 * and imports nothing.
 */

export const CONTENT_SCHEMA = 1;

/** The five groups, in the order the index lists them. */
export const GROUPS = ['Produksi', 'Dagang & distribusi', 'Logistik', 'Jasa & properti', 'Tambang & konstruksi'] as const;
export type BlueprintGroup = (typeof GROUPS)[number];

/** PRD-06, OPS-40: three letters, a hyphen, two digits. */
export const CODE_SHAPE = /^(PRD|OPS)-\d{2}$/;

/**
 * The group of a code (§3): PRD-01…26 Produksi; PRD-45, PRD-47, OPS-44, OPS-46
 * Tambang & konstruksi; OPS-27…36 Dagang & distribusi; OPS-37…43 Logistik;
 * OPS-48…56 Jasa & properti. Null for a code outside those ranges.
 */
export function groupOf(code: string): BlueprintGroup | null {
  const m = /^(PRD|OPS)-(\d{2})$/.exec(code);
  if (!m) return null;
  const n = Number(m[2]);
  if (m[1] === 'PRD') {
    if (n >= 1 && n <= 26) return 'Produksi';
    if (n === 45 || n === 47) return 'Tambang & konstruksi';
    return null;
  }
  if (n === 44 || n === 46) return 'Tambang & konstruksi';
  if (n >= 27 && n <= 36) return 'Dagang & distribusi';
  if (n >= 37 && n <= 43) return 'Logistik';
  if (n >= 48 && n <= 56) return 'Jasa & properti';
  return null;
}

/** The step prefix a code's stages use: PR-E1 for PRD-*, OP-E1 for OPS-*. */
export const stagePrefix = (code: string): 'PR' | 'OP' => (code.startsWith('OPS') ? 'OP' : 'PR');

export interface Geom {
  x: number;
  y: number;
  w: number;
  h: number;
}

export interface Point {
  x: number;
  y: number;
}

/**
 * What a box is, as far as the page needs to know:
 * stage (a stage node on the cycle map), external (another cycle: P2P, INV,
 * R2C, FA…), step (a numbered process step), decision (a diamond), lane (a
 * swimlane band), text (a free label), node (a driver-tree node), other.
 */
export type VertexKind = 'stage' | 'external' | 'step' | 'decision' | 'lane' | 'text' | 'node' | 'other';

export interface Vertex {
  id: string;
  kind: VertexKind;
  /** Plain text, lines joined with "\n". */
  label: string;
  geom: Geom;
  dashed?: boolean;
  /** stage: E1…; step: E1.1…; set when the label names it. */
  ref?: string;
}

export interface Edge {
  id: string;
  /** The polyline, start to end, in page units. */
  points: Point[];
  /** An arrowhead at the last point. */
  arrow: boolean;
  dashed: boolean;
  label?: string;
  source?: string;
  target?: string;
}

export interface Diagram {
  width: number;
  height: number;
  vertices: Vertex[];
  edges: Edge[];
}

export interface Lane {
  label: string;
  y: number;
  h: number;
}

export interface Step {
  /** E2.1 */
  ref: string;
  /** "1" */
  n: string;
  /** The lane the step sits in. */
  role: string | null;
  action: string;
  /** Kept in the data; the page shows no Dokumen row (owner, §5). */
  document: string | null;
  dataBorn: string | null;
  fsli: string | null;
  ueFormula: string | null;
  /** The step's box in the stage diagram. */
  vertexId: string | null;
}

export interface Stage {
  /** E1 */
  id: string;
  /** PR-E1 or OP-E1 */
  ref: string;
  name: string;
  goal: string | null;
  /** Null when the page could not be drawn; the page lists the steps instead. */
  diagram: Diagram | null;
  lanes: Lane[];
  steps: Step[];
}

export interface HiddenPair {
  /** PRD-06-02 */
  id: string;
  /** E2, or null when the pair names no stage. */
  stage: string | null;
  /** "standar lawan aktual" */
  type: string;
  a: string;
  b: string;
  /** "Rugi bila B lebih besar dari A." */
  lossRule: string;
}

export interface TreeNode {
  vertexId: string;
  title: string;
  formula: string | null;
  unit: string | null;
  /** Refs after "Langkah:": E4.1, R2C… */
  steps: string[];
  /** Text after "FSLI:". */
  fsli: string | null;
  root: boolean;
}

export interface DriverTree {
  diagram: Diagram;
  nodes: TreeNode[];
  /** "Langkah" lines and notes under the tree, as written. */
  note: string | null;
}

export interface FsliRow {
  fsli: string;
  /** P&L, BS, CF… as written. */
  statement: string;
  /** E2.1, R2C… */
  steps: string[];
  driver: string;
  ueVariable: string;
}

export interface ReconCheck {
  check: string;
  fromDrivers: string;
  reported: string;
  when: string;
}

export interface FsliMap {
  rows: FsliRow[];
  checks: ReconCheck[];
}

/** A table as the K page writes it: a header and rows of cell text. */
export interface TextTable {
  header: string[];
  rows: string[][];
}

export interface Contribution {
  /** kandang, pelanggan, rute, outlet, tenant… */
  unitLabel: string;
  units: TextTable | null;
  /** "Yang bisa dikerjakan" lines. */
  actions: string[];
  /** Σ contribution − idle cost − unallocated overhead = operating profit, as written. */
  reconciliation: { label: string; value: string }[];
  /** The worst unit, revenue to contribution. */
  waterfall: { title: string; lines: { label: string; value: string }[] } | null;
}

export interface CycleMap {
  diagram: Diagram;
  /** What the map's dashed arrows mean, when it has any: "Panah putus-putus: …". */
  note?: string;
}

export interface Blueprint {
  schema: typeof CONTENT_SCHEMA;
  code: string;
  nameId: string;
  nameEn: string;
  /** What the sub-industry covers, after the English name in the header: "ayam petelur, pedaging, dan breeder". */
  scope?: string;
  group: BlueprintGroup;
  stageCount: number;
  /** sha256 of the source file, so a version can name what it was built from. */
  sourceSha256: string;
  /**
   * "factory" when written by the build script from the drawio file;
   * "mockup" for content transcribed from the approved mockup until the build
   * runs (docs/DECISIONS.md, 2026-12-16).
   */
  origin: 'factory' | 'mockup';
  cycle: CycleMap | null;
  stages: Stage[];
  hiddenPairs: HiddenPair[] | null;
  driverTree: DriverTree | null;
  fsli: FsliMap | null;
  contribution: Contribution | null;
}

/** One card on /finance/blueprints. */
export interface IndexEntry {
  code: string;
  nameId: string;
  nameEn: string;
  group: BlueprintGroup;
  stageCount: number;
  /** The driver tree's root, or null. */
  root: string | null;
  /** The root's first three drivers, as the card shows them. */
  drivers: string[];
}

export interface BlueprintIndex {
  schema: typeof CONTENT_SCHEMA;
  origin: 'factory' | 'mockup';
  entries: IndexEntry[];
}
