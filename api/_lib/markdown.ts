/**
 * Essay HTML (the TipTap mirror in `essays.content`) to Markdown, as a reader sees it.
 *
 * The reference lists inside the body carry the builder's working notes
 * (VERIFIED / UNAVAILABLE / …). The essay pages strip them for readers with
 * publicReferencesHtml; that needs a browser DOM, so here the same rules
 * (stripAnnotations, isUnavailable, citedIndexes from the shared module) run
 * over the Markdown list instead. The MCP never serves what the site hides.
 */
import TurndownService from 'turndown';
// @ts-expect-error no types published for the plugin
import { gfm } from 'turndown-plugin-gfm';
import { citedIndexes, isUnavailable, stripAnnotations } from '../../src/lib/editorial/referenceAnnotations.js';

const turndown = new TurndownService({
  headingStyle: 'atx',
  codeBlockStyle: 'fenced',
  bulletListMarker: '-',
  emDelimiter: '*',
});
turndown.use(gfm);

// Images: keep the alt text and the address, drop data: URIs that would flood the context.
turndown.addRule('image', {
  filter: 'img',
  replacement: (_content, node) => {
    const el = node as Element;
    const src = el.getAttribute('src') ?? '';
    const alt = (el.getAttribute('alt') ?? '').trim();
    if (!src || src.startsWith('data:')) return alt ? `[image: ${alt}]` : '';
    return `![${alt}](${src})`;
  },
});

const ENTITIES: Record<string, string> = { '&amp;': '&', '&quot;': '"', '&#39;': "'", '&lt;': '<', '&gt;': '>' };
const decode = (s: string) => s.replace(/&(?:amp|quot|#39|lt|gt);/g, (e) => ENTITIES[e]);

/**
 * KaTeX nodes from @tiptap/extension-mathematics are empty elements carrying
 * their source in data-latex. Turndown drops empty elements and would escape
 * the TeX, so each becomes a placeholder token and is put back afterwards.
 */
function extractMath(html: string): { html: string; math: string[] } {
  const math: string[] = [];
  const out = html.replace(
    /<(span|div)\b([^>]*?)\sdata-latex="([^"]*)"([^>]*)>[\s\S]*?<\/\1>/g,
    (_m, tag: string, before: string, latex: string, after: string) => {
      const block = tag === 'div' || /data-type="block-math"/.test(before + after);
      const tex = decode(latex);
      math.push(block ? `\n\n$$\n${tex}\n$$\n\n` : `$${tex}$`);
      const token = `MATHTOKEN${math.length - 1}X`;
      return block ? `<p>${token}</p>` : token;
    },
  );
  return { html: out, math };
}

const REF_HEADING = /^#{1,6}\s*references\s*$/i;
const HEADING = /^#{1,6}\s/;
const ITEM = /^(?:\d+\.|[-*+])\s+/;

/** The reference list under a "References" heading, as a reader sees it. */
function cleanReferences(md: string, cited: Set<number>): string {
  const lines = md.split('\n');
  const out: string[] = [];
  let i = 0;
  while (i < lines.length) {
    out.push(lines[i]);
    if (!REF_HEADING.test(lines[i].trim())) {
      i += 1;
      continue;
    }
    i += 1;
    // Gather the section up to the next heading, item by item.
    const items: string[] = [];
    const rest: string[] = [];
    while (i < lines.length && !HEADING.test(lines[i])) {
      const line = lines[i];
      if (ITEM.test(line)) items.push(line.replace(ITEM, '').trim());
      else if (items.length && line.trim()) items[items.length - 1] += ` ${line.trim()}`;
      else if (!items.length && line.trim()) rest.push(line);
      i += 1;
    }
    const kept = items
      .map((text, n) => (isUnavailable(text) && !cited.has(n + 1) ? '' : stripAnnotations(text)))
      .filter(Boolean);
    out.push('', ...rest, ...kept.map((t, n) => `${n + 1}. ${t}`), '');
  }
  return out.join('\n');
}

export function htmlToMarkdown(html: string): string {
  if (!html?.trim()) return '';
  const cited = citedIndexes(html);
  const { html: prepared, math } = extractMath(html);
  const md = turndown.turndown(prepared).replace(/MATHTOKEN(\d+)X/g, (_m, n: string) => math[Number(n)] ?? '');
  return cleanReferences(md, cited)
    .replace(/[ \t]+\n/g, '\n')
    .replace(/\n{3,}/g, '\n\n')
    .trim();
}
