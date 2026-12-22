/**
 * drawio reading for the Industry Blueprints build (docs/prd/industry-blueprints/README.md §3):
 * a small XML tokenizer, page decoding (plain mxGraphModel or deflate-raw +
 * base64 + URI-encoded), label HTML → plain text, and the page layout pass
 * (absolute geometry, edge polylines, page shift).
 *
 * Plain Node (--experimental-strip-types): erasable TypeScript only, Node
 * built-ins only.
 */
import { Buffer } from 'node:buffer';
import { inflateRawSync, inflateSync } from 'node:zlib';

// ---------------------------------------------------------------------------
// XML

export interface XmlNode {
  name: string;
  attrs: Record<string, string>;
  children: XmlNode[];
  /** Concatenated character data directly inside this element (CDATA included). */
  text: string;
}

const XML_ENTITIES: Record<string, string> = { lt: '<', gt: '>', amp: '&', quot: '"', apos: "'" };

/** Decodes the five XML entities and numeric character references; anything else is left as written. */
export function decodeXmlEntities(s: string): string {
  if (s.indexOf('&') < 0) return s;
  return s.replace(/&(#x[0-9a-fA-F]+|#\d+|[a-zA-Z]+);/g, (whole, body: string) => {
    if (body[0] === '#') {
      const cp = body[1] === 'x' || body[1] === 'X' ? parseInt(body.slice(2), 16) : parseInt(body.slice(1), 10);
      return Number.isFinite(cp) && cp >= 0 && cp <= 0x10ffff ? String.fromCodePoint(cp) : whole;
    }
    return XML_ENTITIES[body] ?? whole;
  });
}

/**
 * Parses XML into an element tree under a synthetic `#document` node. Handles
 * comments, processing instructions, DOCTYPE, CDATA, self-closing tags and
 * quoted/unquoted attributes. Throws on unterminated markup.
 */
export function parseXml(src: string): XmlNode {
  const doc: XmlNode = { name: '#document', attrs: {}, children: [], text: '' };
  const stack: XmlNode[] = [doc];
  const len = src.length;
  let i = 0;
  const top = () => stack[stack.length - 1];
  const skipTo = (marker: string, what: string) => {
    const end = src.indexOf(marker, i);
    if (end < 0) throw new Error(`XML: unterminated ${what} at ${i}`);
    i = end + marker.length;
  };
  while (i < len) {
    const lt = src.indexOf('<', i);
    if (lt < 0) {
      top().text += decodeXmlEntities(src.slice(i));
      break;
    }
    if (lt > i) top().text += decodeXmlEntities(src.slice(i, lt));
    i = lt;
    if (src.startsWith('<!--', i)) {
      skipTo('-->', 'comment');
    } else if (src.startsWith('<![CDATA[', i)) {
      const end = src.indexOf(']]>', i);
      if (end < 0) throw new Error(`XML: unterminated CDATA at ${i}`);
      top().text += src.slice(i + 9, end);
      i = end + 3;
    } else if (src.startsWith('<?', i)) {
      skipTo('?>', 'processing instruction');
    } else if (src.startsWith('<!', i)) {
      skipTo('>', 'declaration');
    } else if (src.startsWith('</', i)) {
      const end = src.indexOf('>', i);
      if (end < 0) throw new Error(`XML: unterminated closing tag at ${i}`);
      const name = src.slice(i + 2, end).trim();
      i = end + 1;
      // Lenient: pop to the matching open element; ignore a stray closing tag.
      for (let k = stack.length - 1; k > 0; k--) {
        if (stack[k].name === name) {
          stack.length = k;
          break;
        }
      }
    } else {
      i++;
      const nameMatch = /^[^\s/>]+/.exec(src.slice(i, i + 256));
      if (!nameMatch) throw new Error(`XML: bad tag at ${lt}`);
      const node: XmlNode = { name: nameMatch[0], attrs: {}, children: [], text: '' };
      i += nameMatch[0].length;
      let selfClosing = false;
      for (;;) {
        while (i < len && /\s/.test(src[i])) i++;
        if (i >= len) throw new Error(`XML: unterminated tag <${node.name}> at ${lt}`);
        if (src[i] === '>') {
          i++;
          break;
        }
        if (src[i] === '/' && src[i + 1] === '>') {
          i += 2;
          selfClosing = true;
          break;
        }
        const an = /^[^\s=/>]+/.exec(src.slice(i, i + 256));
        if (!an) throw new Error(`XML: bad attribute in <${node.name}> at ${i}`);
        i += an[0].length;
        while (i < len && /\s/.test(src[i])) i++;
        let value = '';
        if (src[i] === '=') {
          i++;
          while (i < len && /\s/.test(src[i])) i++;
          const q = src[i];
          if (q === '"' || q === "'") {
            const end = src.indexOf(q, i + 1);
            if (end < 0) throw new Error(`XML: unterminated attribute value at ${i}`);
            value = src.slice(i + 1, end);
            i = end + 1;
          } else {
            const m = /^[^\s>]+/.exec(src.slice(i));
            value = m ? m[0] : '';
            i += value.length;
          }
        }
        node.attrs[an[0]] = decodeXmlEntities(value);
      }
      top().children.push(node);
      if (!selfClosing) stack.push(node);
    }
  }
  return doc;
}

/** Depth-first search for elements by name, in document order. */
export function findAll(node: XmlNode, name: string, out: XmlNode[] = []): XmlNode[] {
  for (const c of node.children) {
    if (c.name === name) out.push(c);
    findAll(c, name, out);
  }
  return out;
}

export function findFirst(node: XmlNode, name: string): XmlNode | null {
  for (const c of node.children) {
    if (c.name === name) return c;
    const d = findFirst(c, name);
    if (d) return d;
  }
  return null;
}

// ---------------------------------------------------------------------------
// Page decoding

/**
 * A page's content as mxGraphModel XML. Plain XML (starts with "<") is
 * returned as is; otherwise base64 → inflate raw (zlib-wrapped accepted too)
 * → decodeURIComponent.
 */
export function decodePage(content: string): string {
  const s = content.trim();
  if (s.startsWith('<')) return s;
  if (!/^[A-Za-z0-9+/=\s_-]+$/.test(s)) throw new Error('page content is neither XML nor base64');
  const buf = Buffer.from(s, 'base64');
  let inflated: string;
  try {
    inflated = inflateRawSync(buf).toString('utf8');
  } catch {
    try {
      inflated = inflateSync(buf).toString('utf8');
    } catch {
      throw new Error('page content did not inflate (deflate-raw or zlib)');
    }
  }
  let xml = inflated;
  try {
    xml = decodeURIComponent(inflated);
  } catch {
    // Older drawio wrote the XML without URI encoding; keep it as inflated.
  }
  if (!xml.trimStart().startsWith('<')) throw new Error('decoded page content is not XML');
  return xml.trim();
}

export interface RawPage {
  name: string;
  /** Position in the file, from 0. */
  index: number;
  model: XmlNode | null;
  error: string | null;
}

/** Every `<diagram>` page of a drawio file, decoded. A page that fails to decode carries its error. */
export function readPages(fileText: string): RawPage[] {
  const doc = parseXml(fileText);
  const diagrams = findAll(doc, 'diagram');
  if (diagrams.length === 0) {
    const model = findFirst(doc, 'mxGraphModel');
    return model ? [{ name: '', index: 0, model, error: null }] : [];
  }
  return diagrams.map((d, index) => {
    const name = d.attrs.name ?? '';
    const direct = d.children.find((c) => c.name === 'mxGraphModel');
    if (direct) return { name, index, model: direct, error: null };
    try {
      if (!d.text.trim()) return { name, index, model: null, error: 'empty page' };
      const xml = decodePage(d.text);
      const model = findFirst(parseXml(xml), 'mxGraphModel');
      return model ? { name, index, model, error: null } : { name, index, model: null, error: 'no mxGraphModel in page' };
    } catch (e) {
      return { name, index, model: null, error: (e as Error).message };
    }
  });
}

// ---------------------------------------------------------------------------
// Label HTML → plain text

const HTML_ENTITIES: Record<string, string> = {
  nbsp: '\u00a0', amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", ndash: '–', mdash: '—', middot: '·',
  bull: '•', hellip: '…', rarr: '→', larr: '←', harr: '↔', uarr: '↑', darr: '↓', rArr: '⇒', lArr: '⇐',
  times: '×', divide: '÷', minus: '−', plusmn: '±', le: '≤', ge: '≥', ne: '≠', asymp: '≈', deg: '°',
  sum: '∑', Sigma: 'Σ', sigma: 'σ', Delta: 'Δ', delta: 'δ', laquo: '«', raquo: '»', lsquo: '‘', rsquo: '’',
  ldquo: '“', rdquo: '”', sup2: '²', sup3: '³', frac12: '½', frac14: '¼', frac34: '¾', euro: '€',
  copy: '©', reg: '®', trade: '™', shy: '', zwj: '', zwnj: '', ensp: ' ', emsp: ' ', thinsp: ' ',
  percnt: '%', check: '✓', cross: '✗',
};

/** Decodes HTML named and numeric entities; unknown names are left as written. */
export function decodeHtmlEntities(s: string): string {
  if (s.indexOf('&') < 0) return s;
  return s.replace(/&(#x[0-9a-fA-F]+|#\d+|[a-zA-Z][a-zA-Z0-9]*);/g, (whole, body: string) => {
    if (body[0] === '#') {
      const cp = body[1] === 'x' || body[1] === 'X' ? parseInt(body.slice(2), 16) : parseInt(body.slice(1), 10);
      return Number.isFinite(cp) && cp >= 0 && cp <= 0x10ffff ? String.fromCodePoint(cp) : whole;
    }
    return HTML_ENTITIES[body] ?? whole;
  });
}

const BLOCK_TAGS = new Set(['br', 'div', 'p', 'li', 'ul', 'ol', 'tr', 'table', 'tbody', 'thead', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'blockquote', 'hr', 'pre']);
const CELL_TAGS = new Set(['td', 'th']);

const cleanLine = (s: string) => s.replace(/[ \t\u00a0\u2007\u202f]+/g, ' ').trim();

/**
 * HTML → lines of cells. `<br>` and block boundaries (div, p, li, tr…) start a
 * new line; `<td>`/`<th>` start a new cell within the line (an HTML table in
 * one label); a literal newline starts a new line (mxGraph turns "\n" into
 * <br> in HTML labels). Entities decoded, spaces collapsed, empty lines dropped.
 */
export function htmlToLines(html: string): string[][] {
  const lines: string[][] = [];
  let cells: string[] = [''];
  let inTable = 0;
  const endLine = () => {
    const cleaned = cells.map(cleanLine);
    if (cleaned.some((c) => c !== '')) lines.push(inTable > 0 || cleaned.length > 1 ? cleaned : [cleaned.join(' ').trim()]);
    cells = [''];
  };
  const re = /<!--[\s\S]*?-->|<[^>]*>|[^<]+/g;
  let m: RegExpExecArray | null;
  while ((m = re.exec(html))) {
    const tok = m[0];
    if (tok.startsWith('<!--')) continue;
    if (tok[0] === '<' && tok.length > 1 && /[a-zA-Z/!]/.test(tok[1])) {
      const t = /^<\s*(\/?)\s*([a-zA-Z0-9]+)/.exec(tok);
      if (!t) continue;
      const closing = t[1] === '/';
      const name = t[2].toLowerCase();
      if (name === 'table') inTable += closing ? -1 : 1;
      if (BLOCK_TAGS.has(name)) endLine();
      else if (CELL_TAGS.has(name) && !closing) {
        if (cells.length === 1 && cleanLine(cells[0]) === '') cells = [''];
        else cells.push('');
      }
      continue;
    }
    const text = decodeHtmlEntities(tok);
    const parts = text.split(/\r?\n/);
    parts.forEach((p, k) => {
      if (k > 0) endLine();
      cells[cells.length - 1] += p;
    });
  }
  endLine();
  return lines;
}

/** Plain-text label lines (one cell per line). */
export function plainToLines(text: string): string[][] {
  return text
    .split(/\r?\n/)
    .map(cleanLine)
    .filter((l) => l !== '')
    .map((l) => [l]);
}

/** HTML → plain text: line boundaries become "\n", entities decoded, spaces collapsed, trimmed. */
export function stripHtml(html: string): string {
  return linesToText(htmlToLines(html));
}

export const linesToText = (lines: string[][]) => lines.map((l) => l.filter((c) => c !== '').join(' ')).join('\n');

const LOOKS_HTML = /<\/?\s*(br|div|p|b|i|u|span|font|strong|em|table|tr|td|th|ul|ol|li|h[1-6]|sub|sup|a|hr)\b[^>]*>/i;

/** A cell value as label lines: HTML-stripped when the style says html=1 or the value carries HTML tags. */
export function labelLines(value: string, style: Style): string[][] {
  if (!value) return [];
  const html = style.map.html === '1' || LOOKS_HTML.test(value);
  return html ? htmlToLines(value) : plainToLines(value);
}

// ---------------------------------------------------------------------------
// Cells and styles

export interface Style {
  raw: string;
  /** key=value pairs. */
  map: Record<string, string>;
  /** Bare tokens: rhombus, swimlane, text, ellipse, group… */
  names: Set<string>;
}

export function parseStyle(raw: string): Style {
  const map: Record<string, string> = {};
  const names = new Set<string>();
  for (const tok of raw.split(';')) {
    const t = tok.trim();
    if (!t) continue;
    const eq = t.indexOf('=');
    if (eq < 0) names.add(t);
    else map[t.slice(0, eq)] = t.slice(eq + 1);
  }
  return { raw, map, names };
}

export interface Point {
  x: number;
  y: number;
}

export interface RawCell {
  id: string;
  /** Document order. */
  order: number;
  value: string;
  style: Style;
  vertex: boolean;
  edge: boolean;
  parent: string | null;
  source: string | null;
  target: string | null;
  connectable: boolean;
  geom: { x: number; y: number; w: number; h: number; relative: boolean } | null;
  sourcePoint: Point | null;
  targetPoint: Point | null;
  points: Point[];
}

const num = (v: string | undefined) => {
  const n = v === undefined ? 0 : Number(v);
  return Number.isFinite(n) ? n : 0;
};
const pt = (n: XmlNode): Point => ({ x: num(n.attrs.x), y: num(n.attrs.y) });

/** The cells of an mxGraphModel, in document order; `<object>`/`<UserObject>` wrappers unwrapped (label from the wrapper). */
export function readCells(model: XmlNode): RawCell[] {
  const root = model.children.find((c) => c.name === 'root') ?? model;
  const out: RawCell[] = [];
  for (const el of root.children) {
    let cell: XmlNode | undefined;
    let id: string | undefined;
    let value: string;
    if (el.name === 'mxCell') {
      cell = el;
      id = el.attrs.id;
      value = el.attrs.value ?? '';
    } else if (el.name === 'object' || el.name === 'UserObject') {
      cell = el.children.find((c) => c.name === 'mxCell');
      id = el.attrs.id;
      value = el.attrs.label ?? '';
      if (el.attrs.placeholders === '1') value = value.replace(/%([A-Za-z0-9_]+)%/g, (w, k: string) => el.attrs[k] ?? w);
    } else continue;
    if (!cell || id === undefined) continue;
    const a = cell.attrs;
    const g = cell.children.find((c) => c.name === 'mxGeometry');
    let sourcePoint: Point | null = null;
    let targetPoint: Point | null = null;
    let points: Point[] = [];
    if (g) {
      for (const c of g.children) {
        if (c.name === 'mxPoint' && c.attrs.as === 'sourcePoint') sourcePoint = pt(c);
        else if (c.name === 'mxPoint' && c.attrs.as === 'targetPoint') targetPoint = pt(c);
        else if (c.name === 'Array' && c.attrs.as === 'points') points = c.children.filter((p) => p.name === 'mxPoint').map(pt);
      }
    }
    out.push({
      id,
      order: out.length,
      value,
      style: parseStyle(a.style ?? ''),
      vertex: a.vertex === '1',
      edge: a.edge === '1',
      parent: a.parent ?? null,
      source: a.source ?? null,
      target: a.target ?? null,
      connectable: a.connectable !== '0',
      geom: g
        ? { x: num(g.attrs.x), y: num(g.attrs.y), w: num(g.attrs.width), h: num(g.attrs.height), relative: g.attrs.relative === '1' }
        : null,
      sourcePoint,
      targetPoint,
      points,
    });
  }
  return out;
}

// ---------------------------------------------------------------------------
// Layout: absolute geometry, edge polylines, page shift

export interface LVertex {
  id: string;
  order: number;
  style: Style;
  lines: string[][];
  label: string;
  x: number;
  y: number;
  w: number;
  h: number;
  parent: string | null;
  /** Some other output vertex has this as its parent. */
  isContainer: boolean;
  dashed: boolean;
}

export interface LEdge {
  id: string;
  order: number;
  points: Point[];
  arrow: boolean;
  dashed: boolean;
  label: string;
  source: string | null;
  target: string | null;
}

export interface LaidOutPage {
  vertices: LVertex[];
  edges: LEdge[];
  width: number;
  height: number;
  /** Things the layout could not use (dangling edges…), for the build report. */
  problems: { id: string; text: string }[];
}

export const round2 = (v: number) => {
  const r = Math.round(v * 100) / 100;
  return Object.is(r, -0) ? 0 : r;
};

const isDiamond = (s: Style) => s.raw.includes('rhombus') || s.map.shape === 'mxgraph.flowchart.decision';
const isEllipse = (s: Style) => s.names.has('ellipse') || s.map.shape === 'ellipse';

interface Box {
  x: number;
  y: number;
  w: number;
  h: number;
  style: Style;
}

const centre = (b: Box): Point => ({ x: b.x + b.w / 2, y: b.y + b.h / 2 });

/** Where a ray from the box's centre towards p leaves the box's outline (rectangle, diamond or ellipse). */
function clipToward(b: Box, p: Point): Point {
  const c = centre(b);
  const dx = p.x - c.x;
  const dy = p.y - c.y;
  if ((dx === 0 && dy === 0) || b.w <= 0 || b.h <= 0) return c;
  const hw = b.w / 2;
  const hh = b.h / 2;
  let t: number;
  if (isDiamond(b.style)) t = 1 / (Math.abs(dx) / hw + Math.abs(dy) / hh);
  else if (isEllipse(b.style)) t = 1 / Math.sqrt((dx / hw) ** 2 + (dy / hh) ** 2);
  else t = Math.min(dx === 0 ? Infinity : hw / Math.abs(dx), dy === 0 ? Infinity : hh / Math.abs(dy));
  return { x: c.x + dx * t, y: c.y + dy * t };
}

/** exitX/exitY (or entryX/entryY) fixed connection point, if the style sets one. */
function fixedPoint(b: Box, edgeStyle: Style, which: 'exit' | 'entry'): Point | null {
  const fx = edgeStyle.map[`${which}X`];
  const fy = edgeStyle.map[`${which}Y`];
  if (fx === undefined || fy === undefined) return null;
  const x = Number(fx);
  const y = Number(fy);
  if (!Number.isFinite(x) || !Number.isFinite(y)) return null;
  return { x: b.x + x * b.w + num(edgeStyle.map[`${which}Dx`]), y: b.y + y * b.h + num(edgeStyle.map[`${which}Dy`]) };
}

/** Orthogonal attachment towards a waypoint: straight out of the side the waypoint faces. */
function orthoAttach(b: Box, p: Point): Point {
  const c = centre(b);
  if (p.x >= b.x && p.x <= b.x + b.w && p.y !== c.y) return { x: p.x, y: p.y < c.y ? b.y : b.y + b.h };
  if (p.y >= b.y && p.y <= b.y + b.h && p.x !== c.x) return { x: p.x < c.x ? b.x : b.x + b.w, y: p.y };
  return clipToward(b, p);
}

/** Approximation of drawio's orthogonal router between two boxes without waypoints. */
function routeOrtho(s: Box, t: Box): Point[] {
  const sc = centre(s);
  const tc = centre(t);
  const xlo = Math.max(s.x, t.x);
  const xhi = Math.min(s.x + s.w, t.x + t.w);
  const ylo = Math.max(s.y, t.y);
  const yhi = Math.min(s.y + s.h, t.y + t.h);
  if (xlo <= xhi && (t.y >= s.y + s.h || s.y >= t.y + t.h)) {
    const x = (xlo + xhi) / 2;
    const down = tc.y > sc.y;
    return [{ x, y: down ? s.y + s.h : s.y }, { x, y: down ? t.y : t.y + t.h }];
  }
  if (ylo <= yhi && (t.x >= s.x + s.w || s.x >= t.x + t.w)) {
    const y = (ylo + yhi) / 2;
    const right = tc.x > sc.x;
    return [{ x: right ? s.x + s.w : s.x, y }, { x: right ? t.x : t.x + t.w, y }];
  }
  const dx = tc.x - sc.x;
  const dy = tc.y - sc.y;
  if (Math.abs(dx) >= Math.abs(dy)) {
    const a = { x: dx > 0 ? s.x + s.w : s.x, y: sc.y };
    const b = { x: dx > 0 ? t.x : t.x + t.w, y: tc.y };
    const mx = (a.x + b.x) / 2;
    return [a, { x: mx, y: a.y }, { x: mx, y: b.y }, b];
  }
  const a = { x: sc.x, y: dy > 0 ? s.y + s.h : s.y };
  const b = { x: tc.x, y: dy > 0 ? t.y : t.y + t.h };
  const my = (a.y + b.y) / 2;
  return [a, { x: a.x, y: my }, { x: b.x, y: my }, b];
}

const isOrtho = (s: Style) => /orthogonalEdgeStyle|elbowEdgeStyle|entityRelationEdgeStyle/.test(s.map.edgeStyle ?? '') || s.names.has('orthogonalEdgeStyle');

const samePoint = (a: Point, b: Point) => Math.abs(a.x - b.x) < 1e-9 && Math.abs(a.y - b.y) < 1e-9;

/**
 * Lays a page out: vertices in absolute page coordinates (child geometry added
 * to its containers'), edges as absolute polylines, then everything shifted so
 * the content's top-left is 0,0 and rounded to 2 decimals. Edge-label children
 * (vertices whose parent is an edge) become the edge's label; empty `group`
 * containers are dropped (they draw nothing; their children keep their offset).
 */
export function layoutPage(cells: RawCell[]): LaidOutPage {
  const byId = new Map<string, RawCell>();
  for (const c of cells) if (!byId.has(c.id)) byId.set(c.id, c);
  const problems: { id: string; text: string }[] = [];

  const originMemo = new Map<string, Point>();
  const origin = (id: string, depth = 0): Point => {
    const memo = originMemo.get(id);
    if (memo) return memo;
    const c = byId.get(id);
    if (!c || !c.vertex || !c.geom || depth > 64) return { x: 0, y: 0 };
    const p = c.parent ? origin(c.parent, depth + 1) : { x: 0, y: 0 };
    const o = c.geom.relative ? p : { x: p.x + c.geom.x, y: p.y + c.geom.y };
    originMemo.set(id, o);
    return o;
  };
  const offsetOf = (parentId: string | null): Point => {
    const p = parentId ? byId.get(parentId) : undefined;
    return p && p.vertex ? origin(p.id) : { x: 0, y: 0 };
  };

  const edgeLabels = new Map<string, string[]>();
  const vertices: LVertex[] = [];
  const boxes = new Map<string, Box>();
  for (const c of cells) {
    if (!c.vertex) continue;
    const parent = c.parent ? byId.get(c.parent) : undefined;
    const lines = labelLines(c.value, c.style);
    if (parent && parent.edge) {
      const list = edgeLabels.get(parent.id) ?? [];
      const text = linesToText(lines);
      if (text) list.push(text);
      edgeLabels.set(parent.id, list);
      continue;
    }
    if (!c.geom) {
      problems.push({ id: c.id, text: `vertex without geometry: ${linesToText(lines) || '(no label)'}` });
      continue;
    }
    const o = origin(c.id);
    const box: Box = { x: o.x, y: o.y, w: c.geom.w, h: c.geom.h, style: c.style };
    boxes.set(c.id, box);
    if (c.style.names.has('group') && lines.length === 0) continue;
    vertices.push({
      id: c.id,
      order: c.order,
      style: c.style,
      lines,
      label: linesToText(lines),
      x: box.x,
      y: box.y,
      w: box.w,
      h: box.h,
      parent: c.parent,
      isContainer: false,
      dashed: c.style.map.dashed === '1',
    });
  }
  const outIds = new Set(vertices.map((v) => v.id));
  const parentsWithChildren = new Set(vertices.map((v) => v.parent).filter((p): p is string => p !== null));
  for (const v of vertices) v.isContainer = parentsWithChildren.has(v.id);

  const edges: LEdge[] = [];
  for (const c of cells) {
    if (!c.edge) continue;
    const off = offsetOf(c.parent);
    const add = (p: Point): Point => ({ x: p.x + off.x, y: p.y + off.y });
    const wps = c.points.map(add);
    const sp = c.sourcePoint ? add(c.sourcePoint) : null;
    const tp = c.targetPoint ? add(c.targetPoint) : null;
    const s = c.source ? boxes.get(c.source) : undefined;
    const t = c.target ? boxes.get(c.target) : undefined;
    const ortho = isOrtho(c.style);
    let pts: Point[] | null = null;
    const sFixed = s ? fixedPoint(s, c.style, 'exit') : null;
    const tFixed = t ? fixedPoint(t, c.style, 'entry') : null;
    if (ortho && s && t && wps.length === 0 && !sFixed && !tFixed) {
      pts = routeOrtho(s, t);
    } else {
      const towardEnd = wps[0] ?? tFixed ?? (t ? centre(t) : tp);
      const towardStart = wps[wps.length - 1] ?? sFixed ?? (s ? centre(s) : sp);
      let start: Point | null = sFixed ?? null;
      if (!start && s) start = towardEnd ? (ortho && wps.length ? orthoAttach(s, towardEnd) : clipToward(s, towardEnd)) : centre(s);
      if (!start) start = sp;
      let end: Point | null = tFixed ?? null;
      if (!end && t) end = towardStart ? (ortho && wps.length ? orthoAttach(t, towardStart) : clipToward(t, towardStart)) : centre(t);
      if (!end) end = tp;
      const raw = [start, ...wps, end].filter((p): p is Point => p !== null);
      if (ortho) {
        pts = [];
        raw.forEach((p, k) => {
          if (k > 0) {
            const a = pts![pts!.length - 1];
            if (a.x !== p.x && a.y !== p.y) {
              if (raw.length === 2) {
                if (Math.abs(p.x - a.x) >= Math.abs(p.y - a.y)) {
                  const mx = (a.x + p.x) / 2;
                  pts!.push({ x: mx, y: a.y }, { x: mx, y: p.y });
                } else {
                  const my = (a.y + p.y) / 2;
                  pts!.push({ x: a.x, y: my }, { x: p.x, y: my });
                }
              } else pts!.push({ x: p.x, y: a.y });
            }
          }
          pts!.push(p);
        });
      } else pts = raw;
    }
    const dedup: Point[] = [];
    for (const p of pts) if (!dedup.length || !samePoint(dedup[dedup.length - 1], p)) dedup.push(p);
    const ownLabel = linesToText(labelLines(c.value, c.style));
    const label = ownLabel || (edgeLabels.get(c.id) ?? []).join('\n');
    if (dedup.length < 2) {
      problems.push({ id: c.id, text: `edge without drawable ends (no source/target and no source/target points)${label ? `: ${label}` : ''}` });
      continue;
    }
    edges.push({
      id: c.id,
      order: c.order,
      points: dedup,
      arrow: (c.style.map.endArrow ?? 'classic') !== 'none',
      dashed: c.style.map.dashed === '1',
      label,
      source: c.source && outIds.has(c.source) ? c.source : null,
      target: c.target && outIds.has(c.target) ? c.target : null,
    });
  }

  // Shift so the content's top-left is 0,0; size to the content extent.
  let minX = Infinity;
  let minY = Infinity;
  let maxX = -Infinity;
  let maxY = -Infinity;
  for (const v of vertices) {
    minX = Math.min(minX, v.x);
    minY = Math.min(minY, v.y);
    maxX = Math.max(maxX, v.x + v.w);
    maxY = Math.max(maxY, v.y + v.h);
  }
  for (const e of edges)
    for (const p of e.points) {
      minX = Math.min(minX, p.x);
      minY = Math.min(minY, p.y);
      maxX = Math.max(maxX, p.x);
      maxY = Math.max(maxY, p.y);
    }
  if (!Number.isFinite(minX)) return { vertices, edges, width: 0, height: 0, problems };
  for (const v of vertices) {
    v.x = round2(v.x - minX);
    v.y = round2(v.y - minY);
    v.w = round2(v.w);
    v.h = round2(v.h);
  }
  for (const e of edges) e.points = e.points.map((p) => ({ x: round2(p.x - minX), y: round2(p.y - minY) }));
  return { vertices, edges, width: round2(maxX - minX), height: round2(maxY - minY), problems };
}
