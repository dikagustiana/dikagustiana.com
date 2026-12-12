/**
 * The Finance essay import (owner brief of 11 Dec 2026, essays 10–33): one
 * markdown file with frontmatter → the fields of an existing curriculum stub.
 *
 * Conversion and verification reuse scripts/accounting-import/convert.ts
 * (the same markdown-it → TipTap schema → HTML path, the same text and number
 * normalisation), so the two imports cannot drift apart. What is here is only
 * what differs for Finance:
 *
 *  - the stub is found by its curriculum code. Stubs are numbered by the
 *    module's ORDINAL (`ff-{sort_order}-{nn}`), the essays by the module's
 *    LABEL (`fu-{label}-{nn}`): M08A is ordinal 8, M08B 9, M09 10, M10 11,
 *    M11 12. Matching the raw codes would put fu-09-01 (three-statement model)
 *    on ff-09-01 (DuPont).
 *  - "In brief" in essays 31–33 is not followed by a `---` rule.
 *
 *  - essays 10 and 12 carry display equations as ```latex fences.
 *
 * Pure functions, no I/O.
 */
import type { JSONContent } from '@tiptap/core';

export {
  docStats,
  docText,
  docToHtml,
  htmlToDoc,
  markdownStats,
  markdownToHtml,
  multisetMinus,
  normaliseMarkdown,
  normaliseRendered,
  numbersOf,
  parseFrontmatter,
  stripHeader,
  str,
} from '../accounting-import/convert';

/** CRLF (and stray CR) → LF. The batch mixes both, one file within itself. */
export function normaliseEol(text: string): string {
  return text.replace(/\r\n?/g, '\n');
}

/** Module label → ordinal (`finance_modules.sort_order`) in the Fundamentals track. */
export const FUNDAMENTALS_ORDINAL: Readonly<Record<string, number>> = {
  '01': 1, '02': 2, '03': 3, '04': 4, '05': 5, '06': 6, '07': 7,
  '08a': 8, '08b': 9, '09': 10, '10': 11, '11': 12,
};

export interface Placement {
  /** finance_modules.slug, e.g. t1-m08a */
  moduleSlug: string;
  /** essays.code of the stub, e.g. ff-08-01 */
  stubCode: string;
  /** essays.finance_order the stub carries */
  order: number;
}

/**
 * `code: fu-08a-01` with `module: "T1-M08A …"` → the stub. The code's label
 * and the module's label must agree, so a file whose two fields disagree is
 * refused rather than placed by whichever one is read first.
 */
export function placement(code: string, module: string, track: string): Placement {
  if (track !== 'Fundamentals') throw new Error(`track "${track}" is not Fundamentals`);
  const c = /^fu-(\d\d[ab]?)-(\d\d)$/.exec(code);
  if (!c) throw new Error(`unreadable code "${code}"`);
  const m = /^T1-M(\d\d[AB]?)\b/.exec(module);
  if (!m) throw new Error(`unreadable module "${module}"`);
  const label = c[1];
  if (m[1].toLowerCase() !== label) throw new Error(`code ${code} and module ${module} disagree`);
  const ordinal = FUNDAMENTALS_ORDINAL[label];
  if (!ordinal) throw new Error(`no ordinal for module label ${label}`);
  return {
    moduleSlug: `t1-m${label}`,
    stubCode: `ff-${String(ordinal).padStart(2, '0')}-${c[2]}`,
    order: Number(c[2]),
  };
}

function plainInline(text: string): string {
  return text
    .replace(/\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/\*\*([^*]+)\*\*/g, '$1')
    .replace(/\*([^*]+)\*/g, '$1')
    .replace(/`([^`]+)`/g, '$1')
    .trim();
}

/**
 * The "In brief" bullets → presentation.key_takeaways. The block runs from
 * `**In brief**` to the first line that is neither blank nor a bullet (a
 * `---` rule in 10–30, the first `##` heading in 31–33). Each bullet is one
 * line in this batch; a continuation line would be refused.
 */
export function keyTakeaways(body: string): string[] {
  const start = body.indexOf('**In brief**\n');
  if (start < 0) throw new Error('no "In brief" block');
  const out: string[] = [];
  for (const line of body.slice(start + '**In brief**\n'.length).split('\n')) {
    if (!line.trim()) continue;
    if (line.startsWith('- ')) {
      out.push(plainInline(line.slice(2)));
      continue;
    }
    if (/^\s/.test(line)) throw new Error('"In brief" bullet continues on a second line');
    break;
  }
  if (out.length < 3) throw new Error(`"In brief" has ${out.length} bullets; the publish gate needs 3`);
  return out;
}

// ---------------------------------------------------------------------------
// Display equations: ```latex fences → the schema's blockMath node
// ---------------------------------------------------------------------------

const LATEX_FENCE = /^```latex\n([\s\S]*?)\n```$/gm;

/** The LaTeX source of every ```latex fence, in order, byte for byte. */
export function latexFences(markdown: string): string[] {
  return [...markdown.matchAll(LATEX_FENCE)].map((m) => m[1]);
}

/** The markdown without its latex fences: what the text comparison reads. */
export function withoutLatexFences(markdown: string): string {
  return markdown.replace(LATEX_FENCE, '');
}

/**
 * markdown-it renders a ```latex fence as a code block. The author's intent
 * is a display equation and the schema has one (blockMath, rendered by KaTeX
 * from `data-latex`), so the code block becomes that node with the same
 * source. Any other code block is refused: this batch has none, and one
 * would need a decision, not a default.
 */
export function latexFencesToMath(doc: JSONContent): JSONContent {
  const map = (node: JSONContent): JSONContent => {
    if (node.type === 'codeBlock') {
      if (node.attrs?.language !== 'latex') throw new Error(`code block in language ${node.attrs?.language ?? 'none'}`);
      const text = (node.content ?? []).map((c) => c.text ?? '').join('').replace(/\n$/, '');
      return { type: 'blockMath', attrs: { latex: text } };
    }
    return node.content ? { ...node, content: node.content.map(map) } : node;
  };
  return map(doc);
}

/** The LaTeX of every blockMath node, in order. */
export function docMath(doc: JSONContent): string[] {
  const out: string[] = [];
  const walk = (node: JSONContent) => {
    if (node.type === 'blockMath' || node.type === 'inlineMath') out.push(String(node.attrs?.latex ?? ''));
    for (const c of node.content ?? []) walk(c);
  };
  walk(doc);
  return out;
}

// ---------------------------------------------------------------------------
// The author's local paths (owner decision, 12 Dec 2026)
// ---------------------------------------------------------------------------

/**
 * "Hapus path _referensi, sisakan nama file": a code span naming a file under
 * the author's `_referensi/` folder keeps only the last segment.
 * `_referensi/calc/29-30-data.py` → `29-30-data.py`. A folder keeps its own
 * name with the slash (`_referensi/renewables/src/french/` → `french/`), the
 * same rule where there is no file. Returns the markdown and every change.
 */
export function stripLocalPaths(markdown: string): { text: string; changed: Array<{ from: string; to: string }> } {
  const changed: Array<{ from: string; to: string }> = [];
  const text = markdown.replace(/`_referensi\/((?:[^`/\n]+\/)*?)([^`/\n]+\/?)`/g, (whole, _dirs: string, last: string) => {
    const to = `\`${last}\``;
    changed.push({ from: whole, to });
    return to;
  });
  const left = text.match(/_referensi|_arsip/g);
  if (left) throw new Error(`a local path is left after stripping (${left.length}× ${left[0]})`);
  return { text, changed };
}

// ---------------------------------------------------------------------------
// Literal asterisks
// ---------------------------------------------------------------------------

/**
 * A bold formula line (`> **…**`) whose inside holds a single `*` as a
 * symbol (`x_1*`, the optimal weight) reads, to markdown, as an emphasis
 * delimiter: the reader would see "x_1" and a stray `*` at the line's end.
 * Escaping it (`x_1\*`, as Essay 17 already writes `s\*`) prints exactly the
 * characters the author typed. Returns the markdown and what was escaped.
 */
export function escapeFormulaStars(markdown: string): { text: string; escaped: string[] } {
  const escaped: string[] = [];
  const text = markdown
    .split('\n')
    .map((line) => {
      const m = /^(>\s*\*\*)(.*)(\*\*)$/.exec(line);
      if (!m || !/(?<![\\*])\*(?!\*)/.test(m[2])) return line;
      escaped.push(m[2]);
      return m[1] + m[2].replace(/(?<![\\*])\*(?!\*)/g, '\\*') + m[3];
    })
    .join('\n');
  return { text, escaped };
}

/** Stand-in for a literal `*` while text is compared (the comparison drops markup stars). */
export const STAR = '⁎';

/**
 * Literal stars in markdown (escaped `\*`, or inside a code span) → STAR, so
 * normaliseMarkdown, which strips every `*` as markup, keeps them.
 */
export function protectLiteralStars(markdown: string): string {
  return markdown
    .replace(/`[^`\n]*`/g, (span) => span.replace(/\*/g, STAR))
    .replace(/\\\*/g, STAR)
    .replace(/(?<=\d)\*(?=\d)/g, STAR); // 0.5*55: multiplication, printed as typed
}

/** Heading levels in source order (`##` → 2). */
export function markdownHeadings(markdown: string): number[] {
  const out: number[] = [];
  let fence = false;
  for (const line of markdown.split('\n')) {
    if (line.startsWith('```')) fence = !fence;
    if (fence) continue;
    const h = /^(#{1,6}) /.exec(line);
    if (h) out.push(h[1].length);
  }
  return out;
}
