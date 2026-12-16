/**
 * One drawio file → one Blueprint (docs/prd/industry-blueprints/README.md §3).
 *
 * Every heuristic that decides what a cell means lives here and is named in a
 * comment. Anything a heuristic cannot place goes to the file's report
 * (unparsed cells, notes, missing pages); nothing is dropped silently and no
 * value is made up.
 */
import { createHash } from 'node:crypto';
import { Buffer } from 'node:buffer';
import path from 'node:path';
import type {
  Blueprint,
  Contribution,
  CycleMap,
  Diagram,
  DriverTree,
  FsliMap,
  FsliRow,
  HiddenPair,
  IndexEntry,
  Lane,
  ReconCheck,
  Stage,
  Step,
  TextTable,
  TreeNode,
  VertexKind,
} from '../../src/lib/blueprints/content.ts';
import { CONTENT_SCHEMA, groupOf, stagePrefix } from '../../src/lib/blueprints/content.ts';
import { layoutPage, readCells, readPages } from './drawio.ts';
import type { LEdge, LVertex, XmlNode } from './drawio.ts';

// ---------------------------------------------------------------------------
// Report

export interface UnparsedCell {
  page: string;
  id: string;
  text: string;
}

export interface FileReport {
  file: string;
  code: string | null;
  status: 'built' | 'skipped';
  reason: string | null;
  stageCount: number;
  pagesFound: string[];
  missingPages: string[];
  counts: { steps: number; hiddenPairs: number; treeNodes: number; fsliRows: number; fsliChecks: number; contributionUnits: number };
  notes: string[];
  unparsed: UnparsedCell[];
}

const emptyCounts = () => ({ steps: 0, hiddenPairs: 0, treeNodes: 0, fsliRows: 0, fsliChecks: 0, contributionUnits: 0 });

export function skippedReport(file: string, reason: string, code: string | null = null): FileReport {
  return { file, code, status: 'skipped', reason, stageCount: 0, pagesFound: [], missingPages: [], counts: emptyCounts(), notes: [], unparsed: [] };
}

// ---------------------------------------------------------------------------
// Patterns (each one is a heuristic listed in the build report's header)

/** Code in a file name: the first PRD-nn / OPS-nn. */
const FILE_CODE_RE = /(PRD|OPS)-(\d{2})(?!\d)/i;
/** Stage page names: PR-E3 … / OP-E3 … (not PR-E3.1). */
const STAGE_PAGE_RE = /^(PR|OP)-E(\d+)(?!\d)(?!\.\d)/i;
/** A stage ref at the start of a label: PR-E2, OP-E2 or bare E2 (not E2.1). */
const STAGE_LABEL_RE = /^(?:(PR|OP)-)?E(\d+)(?!\d)(?!\.\d)/;
/** A step ref at the start of a label: PR-E2.1, OP-E2.1, E2.1. */
const STEP_LABEL_RE = /^(?:(PR|OP)-)?E(\d+)\.(\d+)(?!\d)/;
/** An external cycle code as a label's whole first line: P2P, INV, R2C, FA, O2C, H2R… */
const EXTERNAL_RE = /^(?=[A-Z0-9]*[A-Z])[A-Z0-9]{2,5}$/;
/** Hidden-pair id: PRD-06-02. */
const PAIR_ID_RE = /(?<![A-Za-z0-9])(PRD|OPS)-(\d{2})-(\d{2})(?!\d)/g;
/** A stage mention inside text. */
const STAGE_MENTION_RE = /(?<![A-Za-z0-9])(?:(?:PR|OP)-)?E(\d+)(?!\d)/g;
/** A stage goal line. */
const GOAL_RE = /^(tujuan|goal|sasaran)\s*[:：]\s*/i;
/** "Indonesian name (English name)". */
const NAME_RE = /^(.+?)\s*\(([^()]+)\)\s*$/;
/** A value cell: numbers with optional sign, brackets, Rp, unit suffix. */
const VALUE_RE = /^[−–\-+]?\s*\(?\s*(?:Rp\.?\s*)?[−–\-+]?\d[\d.,]*\s*\)?\s*(?:%|jt|juta|rb|ribu|m|M|T|x)?$/;
/** "—", "-", "–" or empty: no value. */
const DASH_RE = /^[—–\-\s]*$/;

/** Row labels under the lanes (normalised: lower case, no trailing colon). */
const ROW_FIELDS: { key: 'document' | 'dataBorn' | 'fsli' | 'ueFormula'; names: string[] }[] = [
  { key: 'document', names: ['dokumen', 'document', 'documents', 'dokumen sumber'] },
  { key: 'dataBorn', names: ['data lahir', 'data yang lahir', 'data born'] },
  { key: 'fsli', names: ['fsli'] },
  { key: 'ueFormula', names: ['rumus ue', 'ue formula', 'rumus unit economics', 'formula ue'] },
];
/** The same fields written inside a step box as "Dokumen: …" lines. */
const INLINE_FIELD_RE = /^(dokumen|document|data lahir|data born|fsli|rumus ue|ue formula)\s*:\s*(.*)$/i;

const norm = (s: string) => s.toLowerCase().replace(/\s+/g, ' ').replace(/[\s:：]+$/, '').trim();
const oneLine = (s: string) => s.replace(/\s*\n\s*/g, ' / ');
const orNull = (s: string | null | undefined) => (s === null || s === undefined || DASH_RE.test(s) ? null : s.trim());
const cmpStr = (a: string, b: string) => (a < b ? -1 : a > b ? 1 : 0);

// ---------------------------------------------------------------------------
// Pages

type PageKind = 'cycle' | 'stage' | 'pairs' | 'ue' | 'fsli' | 'contribution' | 'unknown';

/** Page name → part, by prefix, case-insensitive, tolerant of extra words. */
export function pageKindOf(name: string): { kind: PageKind; stageNo: number | null; prefix: string | null } {
  const n = name.trim();
  const st = STAGE_PAGE_RE.exec(n);
  if (st) return { kind: 'stage', stageNo: Number(st[2]), prefix: st[1].toUpperCase() };
  const none = { stageNo: null, prefix: null };
  if (/^0(\s|$|[.\-_:·])/.test(n) || /peta siklus/i.test(n)) return { kind: 'cycle', ...none };
  if (/^ue(\s|$|[.\-_:·])/i.test(n) || /pohon driver/i.test(n)) return { kind: 'ue', ...none };
  if (/^fsli/i.test(n)) return { kind: 'fsli', ...none };
  if (/^p(\s|$|[.\-_:·])/i.test(n) || /pasangan tersembunyi/i.test(n)) return { kind: 'pairs', ...none };
  if (/^k(\s|$|[.\-_:·])/i.test(n) || /kontribusi/i.test(n)) return { kind: 'contribution', ...none };
  return { kind: 'unknown', ...none };
}

interface PV extends LVertex {
  kind: VertexKind;
  ref?: string;
  consumed: boolean;
  textStyle: boolean;
}

interface Page {
  name: string;
  index: number;
  verts: PV[];
  edges: LEdge[];
  width: number;
  height: number;
}

const isDiamond = (v: LVertex) => v.style.raw.includes('rhombus') || v.style.map.shape === 'mxgraph.flowchart.decision';
const isLaneStyle = (v: LVertex) =>
  v.style.raw.includes('swimlane') || v.style.map.shape === 'pool' || v.style.names.has('pool') || v.style.map.shape === 'swimlane';
/** Text: the drawio `text` style, or no border and no fill (none/transparent/white/unset). */
const isTextStyle = (v: LVertex) => {
  const s = v.style;
  if (s.names.has('text') || s.map.shape === 'text' || s.names.has('edgeLabel')) return true;
  const fill = (s.map.fillColor ?? '').toLowerCase();
  return s.map.strokeColor === 'none' && (fill === '' || fill === 'none' || fill === 'transparent' || fill === '#ffffff' || fill === '#fff' || fill === 'white');
};
const baseKind = (v: LVertex, textStyle: boolean): VertexKind =>
  isDiamond(v) ? 'decision' : isLaneStyle(v) ? 'lane' : textStyle ? 'text' : 'other';

function buildPage(name: string, index: number, model: XmlNode, problems: UnparsedCell[]): Page {
  const laid = layoutPage(readCells(model));
  for (const p of laid.problems) problems.push({ page: name, id: p.id, text: p.text });
  const verts: PV[] = laid.vertices.map((v) => {
    const textStyle = isTextStyle(v);
    return { ...v, kind: baseKind(v, textStyle), consumed: false, textStyle };
  });
  return { name, index, verts, edges: laid.edges, width: laid.width, height: laid.height };
}

const firstLine = (v: { lines: string[][] }) => (v.lines[0] ?? []).filter((c) => c !== '').join(' ');
const flatLines = (v: { lines: string[][] }) => v.lines.map((l) => l.filter((c) => c !== '').join(' '));
const cx = (v: { x: number; w: number }) => v.x + v.w / 2;
const cy = (v: { y: number; h: number }) => v.y + v.h / 2;
const inside = (outer: { x: number; y: number; w: number; h: number }, x: number, y: number) =>
  x > outer.x && x < outer.x + outer.w && y > outer.y && y < outer.y + outer.h;
const overlap = (a0: number, a1: number, b0: number, b1: number) => Math.max(0, Math.min(a1, b1) - Math.max(a0, b0));
const byReading = <T extends { x: number; y: number; id: string }>(a: T, b: T) => a.y - b.y || a.x - b.x || cmpStr(a.id, b.id);

function toDiagram(page: Page): Diagram {
  return {
    width: page.width,
    height: page.height,
    vertices: page.verts.map((v) => ({
      id: v.id,
      kind: v.kind,
      label: v.label,
      geom: { x: v.x, y: v.y, w: v.w, h: v.h },
      ...(v.dashed ? { dashed: true } : {}),
      ...(v.ref ? { ref: v.ref } : {}),
    })),
    edges: page.edges.map((e) => ({
      id: e.id,
      points: e.points,
      arrow: e.arrow,
      dashed: e.dashed,
      ...(e.label ? { label: e.label } : {}),
      ...(e.source ? { source: e.source } : {}),
      ...(e.target ? { target: e.target } : {}),
    })),
  };
}

/** Labelled cells no parser used, reported as unparsed (they stay in the diagram as text/other). */
function reportLeftovers(page: Page, report: FileReport, why: string) {
  for (const v of [...page.verts].sort(byReading)) {
    if (v.consumed || !v.label) continue;
    if (v.kind === 'text' || v.kind === 'other') report.unparsed.push({ page: page.name, id: v.id, text: `${why}: ${oneLine(v.label)}` });
  }
}

// ---------------------------------------------------------------------------
// Reading cells, rows and tables (P, FSLI and K pages)

interface RCell {
  id: string;
  src: PV;
  text: string;
  x: number;
  y: number;
  w: number;
  h: number;
}

/**
 * The page's labelled cells as positioned text. A label holding an HTML table
 * is split into one pseudo-cell per table cell (rows evenly over its height,
 * columns over its width). A labelled container (swimlane) counts only its
 * header band so it does not swallow the rows inside it.
 */
function readingCells(page: Page, filter: (v: PV) => boolean = () => true): RCell[] {
  const out: RCell[] = [];
  for (const v of page.verts) {
    if (!v.label || !filter(v)) continue;
    const multi = v.lines.some((l) => l.length > 1);
    if (multi) {
      const ncols = Math.max(...v.lines.map((l) => l.length));
      const rh = v.h / v.lines.length;
      v.lines.forEach((line, r) => {
        const cw = v.w / (line.length === 1 ? 1 : ncols);
        line.forEach((cell, c) => {
          if (!cell) return;
          out.push({ id: `${v.id}#r${r}c${c}`, src: v, text: cell, x: v.x + c * cw, y: v.y + r * rh, w: line.length === 1 ? v.w : cw, h: rh });
        });
      });
      continue;
    }
    const h = v.isContainer && isLaneStyle(v) ? Math.min(v.h, Number(v.style.map.startSize ?? 26) || 26) : v.h;
    out.push({ id: v.id, src: v, text: v.label, x: v.x, y: v.y, w: v.w, h });
  }
  return out;
}

/** Clusters cells into rows: a cell joins the open row when its centre lies in the row's first cell's vertical span (or vice versa). Rows by y, cells by x. */
function clusterRows(cells: RCell[]): RCell[][] {
  const sorted = [...cells].sort((a, b) => cy(a) - cy(b) || a.x - b.x || cmpStr(a.id, b.id));
  const rows: RCell[][] = [];
  let cur: RCell[] = [];
  for (const c of sorted) {
    const head = cur[0];
    if (head && ((cy(c) >= head.y && cy(c) <= head.y + head.h) || (cy(head) >= c.y && cy(head) <= c.y + c.h))) cur.push(c);
    else {
      if (cur.length) rows.push(cur);
      cur = [c];
    }
  }
  if (cur.length) rows.push(cur);
  return rows.map((r) => r.sort((a, b) => a.x - b.x || a.y - b.y || cmpStr(a.id, b.id)));
}

interface Field {
  key: string;
  re: RegExp;
}
interface Column {
  key: string | null;
  title: string;
  x0: number;
  x1: number;
}

/** A header row: each short cell matched to the first unused field whose pattern fits; null unless the required fields and enough columns match. */
function matchHeader(row: RCell[], fields: Field[], required: string[], minMatched: number): Column[] | null {
  if (row.length < 2) return null;
  const used = new Set<string>();
  const cols: Column[] = [];
  for (const c of row) {
    const t = norm(c.text.replace(/\n/g, ' '));
    const f = t.length <= 40 ? fields.find((fd) => !used.has(fd.key) && fd.re.test(t)) : undefined;
    if (f) used.add(f.key);
    cols.push({ key: f ? f.key : null, title: c.text.replace(/\n/g, ' '), x0: c.x, x1: c.x + c.w });
  }
  if (!required.every((k) => used.has(k)) || used.size < minMatched) return null;
  return cols;
}

interface TableRead {
  rows: Record<string, string>[];
  /** Reading-row index after the table's last row. */
  end: number;
  used: RCell[];
  stray: RCell[];
}

/**
 * Data rows under a header. Stops at a row `isStop` accepts (another table's
 * header), at a vertical gap wider than max(40, 2 × the previous row's height),
 * at a single cell spanning more than one column (a heading), or at a row with
 * no cell over the table. Each cell goes to the column it overlaps most;
 * several cells in one column are joined with "\n".
 */
function readTable(rows: RCell[][], headerIdx: number, cols: Column[], isStop: (r: RCell[]) => boolean): TableRead {
  const out: Record<string, string>[] = [];
  const used: RCell[] = [];
  const stray: RCell[] = [];
  const header = rows[headerIdx];
  let prevBottom = Math.max(...header.map((c) => c.y + c.h));
  let prevH = Math.max(...header.map((c) => c.h));
  const tx0 = Math.min(...cols.map((c) => c.x0));
  const tx1 = Math.max(...cols.map((c) => c.x1));
  let i = headerIdx + 1;
  for (; i < rows.length; i++) {
    const row = rows[i];
    if (isStop(row)) break;
    const top = Math.min(...row.map((c) => c.y));
    if (top - prevBottom > Math.max(40, 2 * prevH)) break;
    if (!row.some((c) => overlap(c.x, c.x + c.w, tx0, tx1) > 0)) break;
    if (row.length === 1 && cols.length >= 3) {
      const spans = cols.filter((col) => overlap(row[0].x, row[0].x + row[0].w, col.x0, col.x1) > 0.5 * (col.x1 - col.x0)).length;
      if (spans > 1) break;
    }
    const rec: Record<string, string> = {};
    for (const c of row) {
      let best = -1;
      let bestOv = 0;
      cols.forEach((col, k) => {
        const ov = overlap(c.x, c.x + c.w, col.x0, col.x1);
        if (ov > bestOv) {
          bestOv = ov;
          best = k;
        }
      });
      const col = best >= 0 ? cols[best] : null;
      if (!col || col.key === null) {
        stray.push(c);
        continue;
      }
      rec[col.key] = rec[col.key] ? `${rec[col.key]}\n${c.text}` : c.text;
      used.push(c);
    }
    out.push(rec);
    prevBottom = Math.max(...row.map((c) => c.y + c.h));
    prevH = Math.max(...row.map((c) => c.h));
  }
  return { rows: out, end: i, used, stray };
}

const findHeader = (rows: RCell[][], fields: Field[], required: string[], minMatched: number, from = 0) => {
  for (let i = from; i < rows.length; i++) {
    const cols = matchHeader(rows[i], fields, required, minMatched);
    if (cols) return { index: i, cols };
  }
  return null;
};

function markUsed(cells: RCell[]) {
  for (const c of cells) c.src.consumed = true;
}

/** Step refs in a cell: split on commas, semicolons, newlines; "PR-"/"OP-" dropped from E-refs; dashes ignored. */
export function parseRefs(s: string | null | undefined): string[] {
  if (!s || DASH_RE.test(s)) return [];
  return s
    .split(/[,;\n]+|\s+(?=(?:(?:PR|OP)-)?E\d)/)
    .map((p) => p.trim().replace(/^(?:PR|OP)-(?=E\d)/, '').replace(/[.\s]+$/, ''))
    .filter((p) => p !== '' && !DASH_RE.test(p));
}

// ---------------------------------------------------------------------------
// Cycle map

function extractCycle(page: Page, report: FileReport): CycleMap {
  for (const v of page.verts) {
    if (v.kind === 'decision' || v.kind === 'lane') continue;
    const first = firstLine(v);
    const st = STAGE_LABEL_RE.exec(first);
    if (st) {
      v.kind = 'stage';
      v.ref = `E${Number(st[2])}`;
      v.consumed = true;
    } else if (EXTERNAL_RE.test(first)) {
      v.kind = 'external';
      v.consumed = true;
    }
  }
  reportLeftovers(page, report, 'cycle map: not a stage or external cycle (kept as text)');
  return { diagram: toDiagram(page) };
}

// ---------------------------------------------------------------------------
// Stage pages

function extractStage(page: Page, stageNo: number, prefix: string, code: string, report: FileReport): Stage {
  const id = `E${stageNo}`;
  const expected = stagePrefix(code);
  if (prefix !== expected) report.notes.push(`page "${page.name}": prefix ${prefix} but ${code} uses ${expected}-E…`);

  // Kinds: decision (rhombus), lane (swimlane/pool style), step (label starts with a step ref).
  for (const v of page.verts) {
    const m = STEP_LABEL_RE.exec(firstLine(v));
    if (m && v.kind !== 'lane') {
      if (v.kind !== 'decision') v.kind = 'step';
      v.ref = `E${Number(m[2])}.${Number(m[3])}`;
    }
  }
  const stepVerts = page.verts.filter((v) => v.ref && (v.kind === 'step' || v.kind === 'decision'));

  // Row labels under the lanes: Dokumen, Data lahir, FSLI, Rumus UE.
  const rowLabels: { key: (typeof ROW_FIELDS)[number]['key']; v: PV }[] = [];
  for (const v of page.verts) {
    if (v.kind === 'step' || v.kind === 'decision' || !v.label) continue;
    const t = norm(v.label.replace(/\n/g, ' '));
    const f = ROW_FIELDS.find((rf) => rf.names.includes(t));
    if (f) {
      rowLabels.push({ key: f.key, v });
      v.consumed = true;
    }
  }
  const rowLabelIds = new Set(rowLabels.map((r) => r.v.id));

  // Lanes drawn as plain wide bands: a non-text box at least 3× as wide as tall holding a step's centre.
  for (const v of page.verts) {
    if (v.kind !== 'other' || rowLabelIds.has(v.id) || v.ref) continue;
    if (v.w >= 3 * v.h && stepVerts.some((s) => inside(v, cx(s), cy(s)))) v.kind = 'lane';
  }
  const laneVerts = page.verts.filter((v) => v.kind === 'lane' && !rowLabelIds.has(v.id));
  // A pool (a lane holding another lane's centre) is not a role lane.
  const roleLanes = laneVerts.filter((v) => !laneVerts.some((o) => o !== v && inside(v, cx(o), cy(o))));
  const laneLabel = new Map<string, string>();
  for (const lane of roleLanes) {
    lane.consumed = true;
    let label = flatLines(lane).join(' ');
    if (!label) {
      // Lane label as a separate text cell inside the band, left of its steps.
      const stepsIn = stepVerts.filter((s) => inside(lane, cx(s), cy(s)));
      const limit = stepsIn.length ? Math.min(...stepsIn.map((s) => s.x)) : Infinity;
      const cand = page.verts
        .filter((t) => !t.ref && t.kind !== 'lane' && t.label && !rowLabelIds.has(t.id) && inside(lane, cx(t), cy(t)) && cx(t) < limit)
        .sort((a, b) => a.x - b.x || a.y - b.y || cmpStr(a.id, b.id))[0];
      if (cand) {
        label = flatLines(cand).join(' ');
        cand.consumed = true;
      } else report.notes.push(`page "${page.name}": lane ${lane.id} has no label`);
    }
    if (lane.h > lane.w) report.notes.push(`page "${page.name}": lane "${label}" is vertical; Lane keeps only y/h`);
    laneLabel.set(lane.id, label);
  }
  for (const v of laneVerts) if (!roleLanes.includes(v)) v.consumed = true;
  const lanes: Lane[] = [...roleLanes].sort(byReading).map((l) => ({ label: laneLabel.get(l.id) ?? '', y: l.y, h: l.h }));

  // Goal and title cells.
  let goal: string | null = null;
  let titleRest = '';
  for (const v of [...page.verts].sort(byReading)) {
    if (v.consumed || v.ref || v.kind === 'lane' || !v.label) continue;
    const lines = flatLines(v);
    if (GOAL_RE.test(lines[0])) {
      if (goal === null) {
        goal = [lines[0].replace(GOAL_RE, ''), ...lines.slice(1)].filter((l) => l !== '').join('\n') || null;
        v.consumed = true;
      } else report.notes.push(`page "${page.name}": second goal cell ignored: ${oneLine(v.label)}`);
      continue;
    }
    const st = STAGE_LABEL_RE.exec(lines[0]);
    if (st && Number(st[2]) === stageNo && !titleRest) {
      titleRest = [lines[0].slice(st[0].length).replace(/^[\s·:.\-—–]+/, ''), ...lines.slice(1)].filter((l) => l !== '').join(' ');
      v.consumed = true;
    }
  }
  let name = page.name.trim().replace(/^(PR|OP)-E\d+\s*[·:.\-—–]?\s*/i, '').trim();
  if (!name) name = titleRest;
  if (!name) report.notes.push(`page "${page.name}": stage has no name`);

  // Steps.
  const steps: Step[] = [];
  const stepByVertex = new Map<string, Step>();
  for (const v of [...stepVerts].sort(byReading)) {
    const lines = flatLines(v);
    const m = STEP_LABEL_RE.exec(lines[0])!;
    const ref = v.ref!;
    if (Number(m[2]) !== stageNo) report.notes.push(`page "${page.name}": step ${ref} sits on stage ${id}'s page`);
    const fields: Partial<Record<'document' | 'dataBorn' | 'fsli' | 'ueFormula', string>> = {};
    const actionLines: string[] = [];
    const rest = lines[0].slice(m[0].length).replace(/^[\s·:.\-—–]+/, '');
    for (const line of [rest, ...lines.slice(1)]) {
      if (!line) continue;
      const f = INLINE_FIELD_RE.exec(line);
      if (f) {
        const k = norm(f[1]);
        const key = k === 'dokumen' || k === 'document' ? 'document' : k === 'fsli' ? 'fsli' : k.startsWith('data') ? 'dataBorn' : 'ueFormula';
        fields[key] = f[2];
      } else actionLines.push(line);
    }
    const lanesAt = roleLanes.filter((l) => inside(l, cx(v), cy(v))).sort((a, b) => a.w * a.h - b.w * b.h || cmpStr(a.id, b.id));
    const step: Step = {
      ref,
      n: String(Number(m[3])),
      role: lanesAt.length ? laneLabel.get(lanesAt[0].id) || null : null,
      action: actionLines.join('\n'),
      document: orNull(fields.document),
      dataBorn: orNull(fields.dataBorn),
      fsli: orNull(fields.fsli),
      ueFormula: orNull(fields.ueFormula),
      vertexId: v.id,
    };
    if (!step.role) report.notes.push(`page "${page.name}": step ${ref} sits in no lane`);
    if (steps.some((s) => s.ref === ref)) report.notes.push(`page "${page.name}": step ref ${ref} appears twice`);
    steps.push(step);
    stepByVertex.set(v.id, step);
    v.consumed = true;
  }

  // Row cells: vertical overlap with a row label's band, then the step box they overlap most in x.
  if (rowLabels.length) {
    const collected = new Map<string, Partial<Record<string, string[]>>>();
    const cands = page.verts.filter((v) => !v.consumed && v.label && !v.ref && v.kind !== 'lane').sort(byReading);
    for (const c of cands) {
      let row: (typeof rowLabels)[number] | null = null;
      let bestOv = 0;
      for (const r of rowLabels) {
        const ov = overlap(c.y, c.y + c.h, r.v.y, r.v.y + r.v.h);
        if (ov > bestOv) {
          bestOv = ov;
          row = r;
        }
      }
      if (!row) continue;
      let target: PV | null = null;
      let bestX = 0;
      for (const s of stepVerts) {
        const ov = overlap(c.x, c.x + c.w, s.x, s.x + s.w);
        if (ov > bestX) {
          bestX = ov;
          target = s;
        }
      }
      if (!target) {
        report.unparsed.push({ page: page.name, id: c.id, text: `"${flatLines(row.v).join(' ')}" row cell under no step: ${oneLine(c.label)}` });
        c.consumed = true;
        continue;
      }
      const bucket = collected.get(target.id) ?? {};
      (bucket[row.key] = bucket[row.key] ?? []).push(flatLines(c).join('\n'));
      collected.set(target.id, bucket);
      c.consumed = true;
    }
    for (const [vid, bucket] of collected) {
      const step = stepByVertex.get(vid)!;
      for (const key of ['document', 'dataBorn', 'fsli', 'ueFormula'] as const) {
        const vals = bucket[key];
        if (!vals) continue;
        if (step[key] !== null) report.notes.push(`page "${page.name}": step ${step.ref} has ${key} both inside its box and in the row; the row wins`);
        step[key] = orNull(vals.join('\n'));
      }
    }
  }
  for (const v of page.verts) if (v.kind === 'decision') v.consumed = true;
  reportLeftovers(page, report, 'stage page: not a step, lane, row cell, goal or title');

  steps.sort((a, b) => Number(a.n) - Number(b.n) || cmpStr(a.ref, b.ref));
  if (!steps.length) report.notes.push(`page "${page.name}": no step boxes (labels starting ${prefix}-${id}.n or ${id}.n) found`);
  return { id, ref: `${prefix}-${id}`, name, goal, diagram: toDiagram(page), lanes, steps };
}

// ---------------------------------------------------------------------------
// Hidden pairs (P page)

const PAIR_FIELDS: Field[] = [
  { key: 'id', re: /^(kode|id|no\.? pasangan|pasangan)\b/ },
  { key: 'stage', re: /^(tahap|stage)\b/ },
  { key: 'type', re: /^(tipe|jenis|type)\b/ },
  { key: 'a', re: /^(a|sisi a)\b/ },
  { key: 'b', re: /^(b|sisi b)\b/ },
  { key: 'loss', re: /^(rugi|kerugian|loss)/ },
];

const trimEnd = (s: string) => s.replace(/[\s.;,]+$/, '').trim();

/** One pair's text after its id: "· type. A: … B: … Rugi bila …". Missing parts come back as "" (reported). */
function parsePairText(t: string): { type: string; a: string; b: string; lossRule: string; end: number } {
  let pos = 0;
  const lead = /^[\s·:\-—–]*/.exec(t)![0];
  pos = lead.length;
  const aAt = t.search(/(?<![A-Za-z0-9])A\s*:/);
  const typeEndM = /\.(?=\s|$)/.exec(t.slice(pos));
  let typeEnd = typeEndM ? pos + typeEndM.index : t.length;
  if (aAt >= 0 && aAt < typeEnd) typeEnd = aAt;
  const type = trimEnd(t.slice(pos, typeEnd));
  const aM = /(?<![A-Za-z0-9])A\s*:\s*/.exec(t.slice(typeEnd));
  const bM = /(?<![A-Za-z0-9])B\s*:\s*/.exec(t.slice(typeEnd));
  const lM = /(?<![A-Za-z0-9])Rugi\b.*?(?:\.(?=\s|$)|$)/s.exec(t.slice(typeEnd));
  const aStart = aM ? typeEnd + aM.index + aM[0].length : -1;
  const bIdx = bM ? typeEnd + bM.index : -1;
  const bStart = bM ? bIdx + bM[0].length : -1;
  const lIdx = lM ? typeEnd + lM.index : -1;
  const a = aStart >= 0 ? trimEnd(t.slice(aStart, bIdx > aStart ? bIdx : lIdx > aStart ? lIdx : t.length)) : '';
  const b = bStart >= 0 ? trimEnd(t.slice(bStart, lIdx > bStart ? lIdx : t.length)) : '';
  const lossRule = lM ? lM[0].trim() : '';
  const end = lM ? lIdx + lM[0].length : bStart >= 0 ? t.length : typeEnd;
  return { type, a, b, lossRule, end };
}

function extractPairs(page: Page, code: string, report: FileReport): HiddenPair[] {
  const cells = readingCells(page);
  const rows = clusterRows(cells);
  const pairs: HiddenPair[] = [];
  const checkPair = (p: HiddenPair) => {
    if (!p.id.startsWith(`${code}-`)) report.notes.push(`hidden pair ${p.id} does not carry the file's code ${code}`);
    const missing = (['type', 'a', 'b', 'lossRule'] as const).filter((k) => !p[k]);
    if (missing.length) report.notes.push(`hidden pair ${p.id}: no ${missing.join(', ')} found`);
    pairs.push(p);
  };

  // Table mode: a header row with A, B (and usually Kode, Tipe, Rugi) columns.
  const head = findHeader(rows, PAIR_FIELDS, ['a', 'b'], 3);
  if (head) {
    const t = readTable(rows, head.index, head.cols, () => false);
    markUsed(rows[head.index]);
    markUsed(t.used);
    for (const c of t.stray) report.unparsed.push({ page: page.name, id: c.src.id, text: `pair table cell outside the columns: ${oneLine(c.text)}` });
    for (const r of t.rows) {
      const idM = new RegExp(PAIR_ID_RE.source).exec(r.id ?? '');
      if (!idM) {
        report.unparsed.push({ page: page.name, id: '(table row)', text: `pair row without an id: ${oneLine(Object.values(r).join(' | '))}` });
        continue;
      }
      const st = new RegExp(STAGE_MENTION_RE.source).exec(r.stage ?? '');
      checkPair({ id: idM[0], stage: st ? `E${Number(st[1])}` : null, type: trimEnd(r.type ?? ''), a: trimEnd(r.a ?? ''), b: trimEnd(r.b ?? ''), lossRule: (r.loss ?? '').trim() });
    }
    reportLeftovers(page, report, 'pairs page: outside the pair table');
    return pairs;
  }

  // Flow mode: read row by row (cells by x), find each id, parse the text up to the next id.
  let full = '';
  const spans: { c: RCell; s: number; e: number }[] = [];
  rows.forEach((row, ri) => {
    if (ri > 0) full += '\n';
    row.forEach((c, ci) => {
      if (ci > 0) full += ' ';
      const s = full.length;
      full += c.text.replace(/\n/g, ' ');
      spans.push({ c, s, e: full.length });
    });
  });
  const used: [number, number][] = [];
  const ids = [...full.matchAll(PAIR_ID_RE)];
  let prevEnd = 0;
  ids.forEach((m, k) => {
    const idStart = m.index!;
    const segStart = idStart + m[0].length;
    const segEnd = k + 1 < ids.length ? ids[k + 1].index! : full.length;
    const seg = full.slice(segStart, segEnd).replace(/\n/g, ' ');
    const p = parsePairText(seg);
    const entryEnd = segStart + p.end;
    used.push([idStart, entryEnd]);
    // Stage: an E-ref inside the entry, else the last one between the previous entry and this id.
    let stage: string | null = null;
    const inEntry = [...full.slice(segStart, entryEnd).matchAll(STAGE_MENTION_RE)][0];
    if (inEntry) stage = `E${Number(inEntry[1])}`;
    else {
      const before = [...full.slice(prevEnd, idStart).matchAll(STAGE_MENTION_RE)];
      const last = before[before.length - 1];
      if (last) {
        stage = `E${Number(last[1])}`;
        used.push([prevEnd + last.index!, prevEnd + last.index! + last[0].length]);
      }
    }
    prevEnd = entryEnd;
    checkPair({ id: m[0], stage, type: p.type, a: p.a, b: p.b, lossRule: p.lossRule });
  });
  for (const sp of spans) if (used.some(([s, e]) => sp.s < e && sp.e > s)) sp.c.src.consumed = true;
  reportLeftovers(page, report, 'pairs page: not part of a pair');
  return pairs;
}

// ---------------------------------------------------------------------------
// Driver tree (UE page)

interface NameFound {
  nameId: string;
  nameEn: string;
  source: string;
}

function parseName(text: string, code: string): { nameId: string; nameEn: string } | null {
  const t = text.replace(new RegExp(`^${code}\\s*[·:\\-—–]?\\s*`), '').trim();
  const m = NAME_RE.exec(t);
  return m ? { nameId: m[1].trim(), nameEn: m[2].trim() } : null;
}

function extractTree(page: Page, code: string, report: FileReport, nameOut: { found: NameFound | null }): DriverTree | null {
  // Nodes: every labelled box that is not text-styled, plus text cells an edge touches.
  const touched = new Set<string>();
  for (const e of page.edges) {
    if (e.source) touched.add(e.source);
    if (e.target) touched.add(e.target);
  }
  for (const v of page.verts) {
    if (!v.label || v.kind === 'lane') continue;
    if (!v.textStyle || touched.has(v.id)) {
      v.kind = 'node';
      v.consumed = true;
    }
  }
  const nodeVerts = page.verts.filter((v) => v.kind === 'node');
  if (!nodeVerts.length) {
    report.notes.push(`page "${page.name}": no driver-tree nodes found`);
    reportLeftovers(page, report, 'driver-tree page');
    return null;
  }
  const nodeIds = new Set(nodeVerts.map((v) => v.id));
  const treeEdges = page.edges.filter((e) => e.source && e.target && nodeIds.has(e.source) && nodeIds.has(e.target));
  const inc = new Map<string, number>();
  const out = new Map<string, number>();
  for (const e of treeEdges) {
    inc.set(e.target!, (inc.get(e.target!) ?? 0) + 1);
    out.set(e.source!, (out.get(e.source!) ?? 0) + 1);
  }
  // Root: the one node with no incoming edge; else the one node with incoming but no outgoing edges (arrows drawn driver → result); else the left-most node.
  const noIn = nodeVerts.filter((v) => !inc.get(v.id));
  const sinks = nodeVerts.filter((v) => inc.get(v.id) && !out.get(v.id));
  let root: PV;
  if (noIn.length === 1) root = noIn[0];
  else if (sinks.length === 1) root = sinks[0];
  else {
    root = [...nodeVerts].sort((a, b) => a.x - b.x || a.y - b.y || cmpStr(a.id, b.id))[0];
    report.notes.push(`page "${page.name}": driver-tree root taken as the left-most node ("${firstLine(root)}")`);
  }

  const nodes: TreeNode[] = [...nodeVerts].sort(byReading).map((v) => {
    const lines = flatLines(v);
    const title = lines[0] ?? '';
    const mid: string[] = [];
    let steps: string[] = [];
    let fsli: string | null = null;
    for (const l of lines.slice(1)) {
      const lm = /^langkah\s*:\s*(.*)$/i.exec(l);
      const fm = /^fsli\s*:\s*(.*)$/i.exec(l);
      if (lm) steps = steps.concat(parseRefs(lm[1]));
      else if (fm) fsli = orNull(fm[1]);
      else mid.push(l);
    }
    let unit: string | null = null;
    const formulaParts: string[] = [];
    for (const l of mid) {
      const um = /\[([^\]]+)\]/.exec(l);
      if (um && unit === null) unit = um[1].trim();
      const rest = (um ? l.replace(um[0], '') : l).trim();
      if (rest) formulaParts.push(rest);
    }
    return { vertexId: v.id, title, formula: formulaParts.length ? formulaParts.join(' ') : null, unit, steps, fsli, root: v === root };
  });

  // Name: "Indonesian (English)" from the root, else a title text naming the code on this page.
  const rootName = parseName(firstLine(root), code);
  if (rootName) nameOut.found = { ...rootName, source: 'driver-tree root' };
  else {
    const titled = page.verts
      .filter((v) => v.kind !== 'node' && v.label && firstLine(v).includes(code))
      .sort(byReading)
      .map((v) => ({ v, n: parseName(firstLine(v), code) }))
      .find((x) => x.n);
    if (titled) {
      nameOut.found = { ...titled.n!, source: `text cell on "${page.name}"` };
      titled.v.consumed = true;
    }
  }

  const noteCells = page.verts.filter((v) => !v.consumed && v.label && v.kind !== 'lane').sort(byReading);
  for (const v of noteCells) v.consumed = true;
  const note = noteCells.length ? noteCells.map((v) => v.label).join('\n') : null;
  reportLeftovers(page, report, 'driver-tree page');
  return { diagram: toDiagram(page), nodes, note };
}

// ---------------------------------------------------------------------------
// FSLI map

const FSLI_FIELDS: Field[] = [
  { key: 'fsli', re: /^(fsli|pos lk|pos)\b/ },
  { key: 'statement', re: /^(lk|laporan|statement|jenis lk)\b/ },
  { key: 'steps', re: /^(langkah|sumber|step|tahap)/ },
  { key: 'ueVariable', re: /(variabel|^ue\b|ue var)/ },
  { key: 'driver', re: /(driver|rumus|formula)/ },
];
const CHECK_FIELDS: Field[] = [
  { key: 'check', re: /^(cek|check)\b/ },
  { key: 'fromDrivers', re: /(hitungan|dari driver|from driver)/ },
  { key: 'reported', re: /(dilaporkan|^laporan|reported)/ },
  { key: 'when', re: /^(kapan|when|frekuensi)/ },
];

function extractFsli(page: Page, report: FileReport): FsliMap | null {
  const rows = clusterRows(readingCells(page));
  const isChecksHeader = (r: RCell[]) => matchHeader(r, CHECK_FIELDS, ['check'], 3) !== null;
  const isRowsHeader = (r: RCell[]) => matchHeader(r, FSLI_FIELDS, ['fsli'], 3) !== null;
  const rowsHead = findHeader(rows, FSLI_FIELDS, ['fsli'], 3);
  const checksHead = findHeader(rows, CHECK_FIELDS, ['check'], 3);
  if (!rowsHead && !checksHead) {
    report.notes.push(`page "${page.name}": no FSLI table header (FSLI | LK | Langkah | Driver | Variabel UE) or check header (Cek | Hitungan dari driver | Dilaporkan | Kapan) found`);
    reportLeftovers(page, report, 'FSLI page');
    return null;
  }
  const fsliRows: FsliRow[] = [];
  if (rowsHead) {
    markUsed(rows[rowsHead.index]);
    for (const col of rowsHead.cols) if (col.key === null) report.notes.push(`page "${page.name}": FSLI column "${col.title}" is not part of the content type; ignored`);
    const t = readTable(rows, rowsHead.index, rowsHead.cols, isChecksHeader);
    markUsed(t.used);
    for (const c of t.stray) report.unparsed.push({ page: page.name, id: c.src.id, text: `FSLI table cell outside a known column: ${oneLine(c.text)}` });
    for (const r of t.rows) {
      if (!r.fsli) {
        report.unparsed.push({ page: page.name, id: '(table row)', text: `FSLI row without an FSLI cell: ${oneLine(Object.values(r).join(' | '))}` });
        continue;
      }
      fsliRows.push({ fsli: r.fsli.replace(/\n/g, ' '), statement: r.statement ?? '', steps: parseRefs(r.steps), driver: r.driver ?? '', ueVariable: r.ueVariable ?? '' });
    }
  } else report.notes.push(`page "${page.name}": no FSLI rows table found`);
  const checks: ReconCheck[] = [];
  if (checksHead) {
    markUsed(rows[checksHead.index]);
    const t = readTable(rows, checksHead.index, checksHead.cols, isRowsHeader);
    markUsed(t.used);
    for (const c of t.stray) report.unparsed.push({ page: page.name, id: c.src.id, text: `check table cell outside a known column: ${oneLine(c.text)}` });
    for (const r of t.rows) {
      if (!r.check) {
        report.unparsed.push({ page: page.name, id: '(table row)', text: `check row without a Cek cell: ${oneLine(Object.values(r).join(' | '))}` });
        continue;
      }
      checks.push({ check: r.check.replace(/\n/g, ' '), fromDrivers: r.fromDrivers ?? '', reported: r.reported ?? '', when: r.when ?? '' });
    }
  } else report.notes.push(`page "${page.name}": no reconciliation check table found`);
  reportLeftovers(page, report, 'FSLI page: outside both tables');
  return { rows: fsliRows, checks };
}

// ---------------------------------------------------------------------------
// Contribution (K page)

const isValue = (s: string) => VALUE_RE.test(s.trim());

/** A label/value pair from a row: two cells with a value on the right, or one line ending in a value. */
function pairOfRow(row: RCell[]): { label: string; value: string } | null {
  if (row.length === 2 && isValue(row[1].text) && !isValue(row[0].text)) return { label: row[0].text.replace(/\n/g, ' '), value: row[1].text.trim() };
  if (row.length === 1 && !row[0].text.includes('\n')) return pairOfLine(row[0].text);
  return null;
}
function pairOfLine(line: string): { label: string; value: string } | null {
  const m = /^(.*?\S)\s+([−–\-+]?\s*\(?\s*(?:Rp\.?\s*)?[−–\-+]?\d[\d.,]*\s*\)?\s*(?:%|jt|juta|rb|ribu|m|M|T|x)?)$/.exec(line.trim());
  return m && !isValue(m[1]) ? { label: m[1].trim(), value: m[2].trim() } : null;
}

/**
 * Contiguous label/value rows from rows[i] downwards (and upwards when asked),
 * looking only at cells overlapping the x-span [x0, x1] (so a box beside the
 * block in the same row does not break it), with the same gap limit as tables.
 */
function pairBlock(rows: RCell[][], i: number, upward: boolean, span: [number, number]): { pairs: { label: string; value: string }[]; cells: RCell[] } {
  const sub = (k: number) => rows[k].filter((c) => overlap(c.x, c.x + c.w, span[0], span[1]) > 0);
  const pairs: { label: string; value: string }[] = [];
  const cells: RCell[] = [];
  const gapOk = (a: RCell[], b: RCell[]) =>
    a.length > 0 && b.length > 0 && Math.min(...b.map((c) => c.y)) - Math.max(...a.map((c) => c.y + c.h)) <= Math.max(40, 2 * Math.max(...a.map((c) => c.h)));
  const first = pairOfRow(sub(i));
  if (!first) return { pairs, cells };
  pairs.push(first);
  cells.push(...sub(i));
  if (upward) {
    for (let k = i - 1; k >= 0 && gapOk(sub(k), sub(k + 1)); k--) {
      const p = pairOfRow(sub(k));
      if (!p) break;
      pairs.unshift(p);
      cells.push(...sub(k));
    }
  }
  for (let k = i + 1; k < rows.length && gapOk(sub(k - 1), sub(k)); k++) {
    const p = pairOfRow(sub(k));
    if (!p) break;
    pairs.push(p);
    cells.push(...sub(k));
  }
  return { pairs, cells };
}

function extractContribution(page: Page, report: FileReport): Contribution {
  const cells = readingCells(page);
  const rows = clusterRows(cells);

  // Units table: the first row of ≥3 short non-numeric cells followed by a row with ≥2 cells under it.
  let units: TextTable | null = null;
  let unitLabel = '';
  for (let i = 0; i + 1 < rows.length && !units; i++) {
    const row = rows[i];
    if (row.length < 3 || row.some((c) => c.text.length > 40 || isValue(c.text))) continue;
    const cols: Column[] = row.map((c, k) => ({ key: String(k), title: c.text.replace(/\n/g, ' '), x0: c.x, x1: c.x + c.w }));
    const t = readTable(rows, i, cols, () => false);
    if (!t.rows.length || !t.rows.some((r) => Object.keys(r).length >= 2)) continue;
    markUsed(row);
    markUsed(t.used);
    for (const c of t.stray) report.unparsed.push({ page: page.name, id: c.src.id, text: `units table cell outside the columns: ${oneLine(c.text)}` });
    units = { header: cols.map((c) => c.title), rows: t.rows.map((r) => cols.map((c) => (r[c.key!] ?? '').replace(/\n/g, ' '))) };
    unitLabel = cols[0].title.toLowerCase();
  }
  if (!unitLabel) {
    const m = /per\s+(.+)$/i.exec(page.name.trim());
    if (m) unitLabel = m[1].trim().toLowerCase();
  }
  if (!units) report.notes.push(`page "${page.name}": no units table found`);
  if (!unitLabel) report.notes.push(`page "${page.name}": no unit label found`);

  // Actions: lines under a "…dikerjakan" heading, else every "•" line on the page.
  const strip = (l: string) => l.replace(/^[•·\-–*]\s*/, '').trim();
  let actions: string[] = [];
  const headIdx = cells.findIndex((c) => /dikerjakan/i.test(c.text));
  if (headIdx >= 0) {
    const h = cells[headIdx];
    h.src.consumed = true;
    const lines = h.text.split('\n');
    const at = lines.findIndex((l) => /dikerjakan/i.test(l));
    actions = lines.slice(at + 1).map(strip).filter(Boolean);
    if (!actions.length) {
      let bottom = h.y + h.h;
      const below = cells.filter((c) => c !== h && c.y >= h.y + h.h - 1 && overlap(c.x, c.x + c.w, h.x, h.x + h.w) > 0).sort((a, b) => a.y - b.y || a.x - b.x);
      for (const c of below) {
        if (c.y - bottom > Math.max(40, 2 * h.h) || /laba operasi|waterfall|terburuk/i.test(c.text)) break;
        actions.push(...c.text.split('\n').map(strip).filter(Boolean));
        c.src.consumed = true;
        bottom = c.y + c.h;
      }
    }
  } else {
    for (const c of [...cells].sort(byReading)) {
      const bl = c.text.split('\n').filter((l) => /^•/.test(l.trim()));
      if (bl.length) {
        actions.push(...bl.map(strip));
        c.src.consumed = true;
      }
    }
  }

  // Reconciliation: the label/value block holding "Laba operasi".
  let reconciliation: { label: string; value: string }[] = [];
  const anchorRow = rows.findIndex((r) => r.some((c) => /laba operasi/i.test(c.text)));
  if (anchorRow >= 0) {
    const anchor = rows[anchorRow].find((c) => /laba operasi/i.test(c.text))!;
    const lines = anchor.text.split('\n');
    if (lines.length > 1) {
      reconciliation = lines.map(pairOfLine).filter((p): p is { label: string; value: string } => p !== null);
      anchor.src.consumed = true;
    } else {
      // The anchor's columns: from the "Laba operasi" cell to the first value cell right of it.
      const valueCell = rows[anchorRow].find((c) => c.x >= anchor.x + anchor.w - 1 && isValue(c.text));
      const block = pairBlock(rows, anchorRow, true, [anchor.x, valueCell ? valueCell.x + valueCell.w : anchor.x + anchor.w]);
      reconciliation = block.pairs;
      markUsed(block.cells);
    }
  }
  if (!reconciliation.length) report.notes.push(`page "${page.name}": no reconciliation lines (label/value around "Laba operasi") found`);

  // Waterfall: a heading with waterfall/terburuk/worst and the label/value rows under it.
  let waterfall: Contribution['waterfall'] = null;
  const wfRow = rows.findIndex((r) => r.some((c) => /waterfall|terburuk|worst/i.test(c.text)));
  if (wfRow >= 0) {
    const h = rows[wfRow].find((c) => /waterfall|terburuk|worst/i.test(c.text))!;
    const lines = h.text.split('\n');
    const at = lines.findIndex((l) => /waterfall|terburuk|worst/i.test(l));
    let wl = lines.slice(at + 1).map(pairOfLine).filter((p): p is { label: string; value: string } => p !== null);
    if (!wl.length && wfRow + 1 < rows.length) {
      const block = pairBlock(rows, wfRow + 1, false, [h.x, h.x + h.w]);
      wl = block.pairs;
      markUsed(block.cells);
    }
    h.src.consumed = true;
    waterfall = { title: lines[at].trim(), lines: wl };
  }
  reportLeftovers(page, report, 'contribution page: not in the units table, actions, reconciliation or waterfall');
  return { unitLabel, units, actions, reconciliation, waterfall };
}

// ---------------------------------------------------------------------------
// File → Blueprint

export interface Extracted {
  blueprint: Blueprint | null;
  report: FileReport;
}

const PART_LABEL: Record<Exclude<PageKind, 'stage' | 'unknown'>, string> = {
  cycle: '0 Peta siklus (cycle map)',
  pairs: 'P Pasangan tersembunyi (hidden pairs)',
  ue: 'UE Pohon driver (driver tree)',
  fsli: 'FSLI map dan rekonsiliasi',
  contribution: 'K Kontribusi (contribution)',
};

/** Words of the file name without the code and extension, as a last-resort name. */
const nameFromFile = (file: string) =>
  path
    .basename(file)
    .replace(/\.drawio$/i, '')
    .replace(FILE_CODE_RE, '')
    .replace(/[_]+/g, ' ')
    .replace(/^[\s·:\-—–.]+|[\s·:\-—–.]+$/g, '')
    .replace(/\s+/g, ' ')
    .trim();

/** Wraps one part's extraction: an exception becomes a null part and a report note. */
function guard<T>(report: FileReport, what: string, fn: () => T): T | null {
  try {
    return fn();
  } catch (e) {
    report.notes.push(`${what} could not be read: ${(e as Error).message}`);
    return null;
  }
}

export function extractBlueprint(fileName: string, bytes: Uint8Array): Extracted {
  const file = path.basename(fileName);
  const cm = FILE_CODE_RE.exec(file);
  if (!cm) return { blueprint: null, report: skippedReport(file, 'no PRD-nn / OPS-nn code in the file name') };
  const code = `${cm[1].toUpperCase()}-${cm[2]}`;
  const group = groupOf(code);
  if (!group) return { blueprint: null, report: skippedReport(file, `code ${code} belongs to no group`, code) };
  const report: FileReport = { ...skippedReport(file, '', code), status: 'built', reason: null };
  const sourceSha256 = createHash('sha256').update(bytes).digest('hex');

  let text = Buffer.from(bytes).toString('utf8');
  if (text.charCodeAt(0) === 0xfeff) text = text.slice(1);
  let raw: ReturnType<typeof readPages>;
  try {
    raw = readPages(text);
  } catch (e) {
    return { blueprint: null, report: skippedReport(file, `not readable as drawio XML: ${(e as Error).message}`, code) };
  }
  if (!raw.length) return { blueprint: null, report: skippedReport(file, 'no pages in the file', code) };

  const pages: { page: Page; kind: PageKind; stageNo: number | null; prefix: string | null }[] = [];
  const firstOf = new Map<PageKind, Page>();
  const undecoded = new Map<PageKind, string>();
  const undecodedStages: { name: string; stageNo: number; prefix: string }[] = [];
  for (const rp of raw) {
    report.pagesFound.push(rp.name);
    const pk = pageKindOf(rp.name);
    if (pk.kind === 'unknown') {
      report.notes.push(`page "${rp.name}" matches no known page name; not read`);
      continue;
    }
    if (!rp.model) {
      report.notes.push(`page "${rp.name}" could not be decoded: ${rp.error}`);
      if (pk.kind === 'stage') undecodedStages.push({ name: rp.name, stageNo: pk.stageNo!, prefix: pk.prefix! });
      else if (!undecoded.has(pk.kind)) undecoded.set(pk.kind, rp.name);
      continue;
    }
    const page = buildPage(rp.name, rp.index, rp.model, report.unparsed);
    if (pk.kind !== 'stage') {
      if (firstOf.has(pk.kind)) {
        report.notes.push(`page "${rp.name}" repeats a ${pk.kind} page; only the first is read`);
        continue;
      }
      firstOf.set(pk.kind, page);
    }
    pages.push({ page, ...pk });
  }

  // Code cross-check against the content.
  const mentioned = new Set<string>();
  for (const rp of raw) for (const m of rp.name.matchAll(/(PRD|OPS)-(\d{2})(?!\d)/g)) mentioned.add(m[0]);
  for (const { page } of pages) for (const v of page.verts) for (const m of v.label.matchAll(/(PRD|OPS)-(\d{2})(?!\d)/g)) mentioned.add(m[0]);
  const others = [...mentioned].filter((c) => c !== code).sort(cmpStr);
  if (others.length) report.notes.push(`content mentions other codes: ${others.join(', ')}`);
  if (!mentioned.has(code)) report.notes.push(`code ${code} (from the file name) does not appear in the content`);

  const pageOf = (k: PageKind) => firstOf.get(k) ?? null;
  for (const k of Object.keys(PART_LABEL) as (keyof typeof PART_LABEL)[]) {
    if (pageOf(k)) continue;
    const bad = undecoded.get(k);
    report.missingPages.push(bad ? `${PART_LABEL[k]}: page "${bad}" present but could not be decoded` : PART_LABEL[k]);
  }
  for (const u of undecodedStages) report.missingPages.push(`stage page "${u.name}" present but could not be decoded`);

  const cyclePage = pageOf('cycle');
  const cycle = cyclePage ? guard(report, 'cycle map', () => extractCycle(cyclePage, report)) : null;

  const stagePages = pages.filter((p) => p.kind === 'stage').sort((a, b) => a.stageNo! - b.stageNo! || a.page.index - b.page.index);
  if (!stagePages.length && !undecodedStages.length) report.missingPages.push('stage pages (PR-E… / OP-E…)');
  // A stage page that could not be decoded or read still counts: a stub with no diagram and no steps.
  const stub = (name: string, stageNo: number, prefix: string): Stage => ({
    id: `E${stageNo}`,
    ref: `${prefix}-E${stageNo}`,
    name: name.trim().replace(/^(PR|OP)-E\d+\s*[·:.\-—–]?\s*/i, '').trim(),
    goal: null,
    diagram: null,
    lanes: [],
    steps: [],
  });
  const stages: Stage[] = [];
  for (const sp of stagePages) {
    if (stages.some((s) => s.id === `E${sp.stageNo}`)) {
      report.notes.push(`page "${sp.page.name}" repeats stage E${sp.stageNo}; only the first is read`);
      continue;
    }
    const st = guard(report, `stage page "${sp.page.name}"`, () => extractStage(sp.page, sp.stageNo!, sp.prefix!, code, report));
    if (st) stages.push(st);
    else stages.push(stub(sp.page.name, sp.stageNo!, sp.prefix!));
  }
  for (const u of undecodedStages) if (!stages.some((s) => s.id === `E${u.stageNo}`)) stages.push(stub(u.name, u.stageNo, u.prefix));
  stages.sort((a, b) => Number(a.id.slice(1)) - Number(b.id.slice(1)));
  stagePages.forEach((sp, k) => {
    if (sp.stageNo !== k + 1) report.notes.push(`stage pages are not numbered 1…n (found E${sp.stageNo} at position ${k + 1})`);
  });
  if (cycle) {
    const onMap = new Set(cycle.diagram.vertices.filter((v) => v.kind === 'stage').map((v) => v.ref));
    for (const s of stages) if (!onMap.has(s.id)) report.notes.push(`stage ${s.id} has a page but no node on the cycle map`);
    for (const r of [...onMap].sort()) if (r && !stages.some((s) => s.id === r)) report.notes.push(`cycle map shows ${r} but there is no stage page for it`);
  }

  const pairsPage = pageOf('pairs');
  const hiddenPairs = pairsPage ? guard(report, 'hidden pairs', () => extractPairs(pairsPage, code, report)) : null;

  const nameOut: { found: NameFound | null } = { found: null };
  const uePage = pageOf('ue');
  const driverTree = uePage ? guard(report, 'driver tree', () => extractTree(uePage, code, report, nameOut)) : null;

  const fsliPage = pageOf('fsli');
  const fsli = fsliPage ? guard(report, 'FSLI map', () => extractFsli(fsliPage, report)) : null;

  const kPage = pageOf('contribution');
  const contribution = kPage ? guard(report, 'contribution', () => extractContribution(kPage, report)) : null;

  // Name: driver-tree root / UE title; else a cycle-map text naming the code; else the file name.
  if (!nameOut.found && cyclePage) {
    const v = [...cyclePage.verts].sort(byReading).find((x) => x.kind === 'text' && firstLine(x).includes(code) && parseName(firstLine(x), code));
    if (v) nameOut.found = { ...parseName(firstLine(v), code)!, source: `text cell on "${cyclePage.name}"` };
  }
  let nameId: string;
  let nameEn: string;
  if (nameOut.found) {
    nameId = nameOut.found.nameId;
    nameEn = nameOut.found.nameEn;
    if (nameOut.found.source !== 'driver-tree root') report.notes.push(`name taken from ${nameOut.found.source}`);
  } else {
    nameId = nameFromFile(file);
    nameEn = '';
    report.notes.push(`no "Name (English name)" label found; nameId from the file name ("${nameId}"), nameEn empty`);
  }

  report.stageCount = stages.length;
  report.counts = {
    steps: stages.reduce((n, s) => n + s.steps.length, 0),
    hiddenPairs: hiddenPairs?.length ?? 0,
    treeNodes: driverTree?.nodes.length ?? 0,
    fsliRows: fsli?.rows.length ?? 0,
    fsliChecks: fsli?.checks.length ?? 0,
    contributionUnits: contribution?.units?.rows.length ?? 0,
  };

  const blueprint: Blueprint = {
    schema: CONTENT_SCHEMA,
    code,
    nameId,
    nameEn,
    group,
    stageCount: stages.length,
    sourceSha256,
    origin: 'factory',
    cycle,
    stages,
    hiddenPairs,
    driverTree,
    fsli,
    contribution,
  };
  return { blueprint, report };
}

/** The index card of a blueprint: root title and the root's first three neighbours in vertical order. */
export function indexEntryOf(bp: Blueprint): IndexEntry {
  let root: string | null = null;
  let drivers: string[] = [];
  const tree = bp.driverTree;
  const rootNode = tree?.nodes.find((n) => n.root);
  if (tree && rootNode) {
    root = rootNode.title;
    const geom = new Map(tree.diagram.vertices.map((v) => [v.id, v.geom]));
    const byId = new Map(tree.nodes.map((n) => [n.vertexId, n]));
    const nb = new Set<string>();
    for (const e of tree.diagram.edges) {
      if (e.source === rootNode.vertexId && e.target && byId.has(e.target)) nb.add(e.target);
      if (e.target === rootNode.vertexId && e.source && byId.has(e.source)) nb.add(e.source);
    }
    drivers = [...nb]
      .sort((a, b) => geom.get(a)!.y - geom.get(b)!.y || geom.get(a)!.x - geom.get(b)!.x || cmpStr(a, b))
      .slice(0, 3)
      .map((id) => byId.get(id)!.title);
  }
  return { code: bp.code, nameId: bp.nameId, nameEn: bp.nameEn, group: bp.group, stageCount: bp.stageCount, root, drivers };
}
