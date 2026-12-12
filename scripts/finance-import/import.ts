/**
 * Import Finance essays 10–33 (owner brief of 11 Dec 2026) into their
 * existing curriculum stubs, as drafts.
 *
 *   npx vite-node scripts/finance-import/import.ts -- --src <dir> --out <dir> [--only 29,30]
 *
 * <dir> holds the essays as NN-<slug>.md; only NN 10–33 are read (00-*,
 * PROMPT-*, *.patterns.md and other numbers are skipped; _referensi/ and
 * _arsip/ are never read). The Supabase client the schema imports needs
 * VITE_SUPABASE_URL and VITE_SUPABASE_PUBLISHABLE_KEY set to anything; the
 * script sends nothing. The source and the
 * output stay out of the repo: the bodies are unpublished prose.
 *
 * Every run converts and checks each file and refuses the whole batch on the
 * first failure:
 *  - the body must open with the frontmatter's title and deck, and the
 *    frontmatter's url must be the canonical /finance/fundamentals/<slug>;
 *  - code and module must name the same module (see convert.ts placement);
 *  - headings, tables (rows × columns), blockquotes and their paragraphs must
 *    survive conversion, with no link and no level change;
 *  - the text must be the markdown's word for word, and the numbers the
 *    markdown's in order, both in the stored document AND in the page the
 *    site renders from it (ArticleBody, the component the essay page uses);
 *  - HTML ↔ JSON must round-trip.
 * One text rule, the owner's of 12 Dec 2026: a `_referensi/…` path keeps only
 * its file name (convert.ts stripLocalPaths). Nothing else is corrected.
 *
 * Output in --out: report.md / report.json, and sql/:
 *  - 00-preflight.sql  read-only: the stubs as they are now, slug clashes.
 *                      Run first and read it: a stub with content stops here.
 *  - NN-<slug>.sql     one transaction per essay. It fills the stub found by
 *                      `essays.code`, sets the frontmatter slug, and writes one
 *                      `migration` revision. It aborts, changing nothing, if
 *                      the stub is missing, published, in another module, has
 *                      other content, or the slug is taken. Never sets
 *                      published/status/date: the row stays a draft.
 *                      Re-running it changes nothing and writes no revision.
 *  - 99-verify.sql     read-only: what was written, and what `anon` sees.
 *
 * Data writes in this repo go through the Supabase MCP (execute_sql), psql or
 * the dashboard SQL editor; the script holds no key and sends nothing.
 */
import { readFileSync, readdirSync, writeFileSync, mkdirSync, existsSync, rmSync } from 'node:fs';
import { join } from 'node:path';
import { createHash } from 'node:crypto';
import { isDeepStrictEqual } from 'node:util';
import { JSDOM } from 'jsdom';

const dom = new JSDOM('<!doctype html><html><body></body></html>', { url: 'http://localhost/' });
Object.assign(globalThis, {
  window: dom.window,
  document: dom.window.document,
  localStorage: dom.window.localStorage,
  sessionStorage: dom.window.sessionStorage,
  DOMParser: dom.window.DOMParser,
  Node: dom.window.Node,
  HTMLElement: dom.window.HTMLElement,
  Element: dom.window.Element,
});

function arg(name: string): string | undefined {
  const i = process.argv.indexOf(name);
  return i >= 0 ? process.argv[i + 1] : undefined;
}

const md5 = (s: string) => createHash('md5').update(s, 'utf8').digest('hex');

function literal(text: string, tag: string): string {
  if (text.includes(`$${tag}$`)) throw new Error(`text contains $${tag}$`);
  return `$${tag}$${text}$${tag}$`;
}
const quoted = (v: unknown) => (v === null || v === undefined ? 'null' : `'${String(v).replace(/'/g, "''")}'`);

/** Text and structure of the page ArticleBody renders from `content`. */
async function renderedPage(html: string) {
  const React = await import('react');
  const { renderToStaticMarkup } = await import('react-dom/server');
  const { ArticleBody } = await import('@/components/editorial/ArticleBody');
  const markup = renderToStaticMarkup(React.createElement(ArticleBody, { content: html }));
  const page = new JSDOM(`<!doctype html><body>${markup}</body>`).window.document;
  // Chrome that is not the essay's words: heading copy-link buttons.
  page.querySelectorAll('button, [aria-hidden="true"], svg').forEach((n) => n.remove());
  const count = (sel: string) => page.querySelectorAll(sel).length;
  const blocks: string[] = [];
  page.querySelectorAll('h1,h2,h3,h4,h5,h6,p,li,th,td').forEach((el) => {
    // Innermost text blocks only: a <li><p> is counted once.
    if (el.querySelector('p,li,th,td')) return;
    blocks.push(el.textContent ?? '');
  });
  // Display equations before KaTeX loads: the LaTeX source in <pre><code>.
  const math = [...page.querySelectorAll('pre > code')].map((el) => el.textContent ?? '');
  return {
    text: blocks.join('\n'),
    math,
    census: {
      h1: count('h1'), h2: count('h2'), h3: count('h3'), h4plus: count('h4,h5,h6'),
      tables: count('table'), rows: count('tr'), blockquotes: count('blockquote'),
      links: count('a[href]'),
    },
  };
}

async function main() {
  const conv = await import('./convert');
  const src = arg('--src');
  const out = arg('--out');
  if (!src || !out) throw new Error('--src and --out are required');
  const only = arg('--only')?.split(',').map((s) => s.trim().padStart(2, '0'));
  if (existsSync(join(out, 'sql'))) rmSync(join(out, 'sql'), { recursive: true });
  mkdirSync(join(out, 'sql'), { recursive: true });

  const files = readdirSync(src)
    .filter((f) => /^\d\d-[a-z0-9-]+\.md$/.test(f) && !f.startsWith('00-') && !f.endsWith('.patterns.md'))
    // This batch is 10–33; the author's folder also holds other essays.
    .filter((f) => Number(f.slice(0, 2)) >= 10 && Number(f.slice(0, 2)) <= 33)
    .filter((f) => !only || only.includes(f.slice(0, 2)))
    .sort();
  if (only && files.length !== only.length) throw new Error(`--only ${only.join(',')} matched ${files.length} files`);
  if (!files.length) throw new Error('no essay files');

  const rows: Array<Record<string, unknown>> = [];
  const seenSlugs = new Set<string>();
  const seenStubs = new Set<string>();

  for (const file of files) {
    const raw = readFileSync(join(src, file), 'utf8');
    const text = conv.normaliseEol(raw);
    const { fm, body } = conv.parseFrontmatter(text);
    const title = conv.str(fm, 'title');
    const deck = conv.str(fm, 'deck');
    const slug = conv.str(fm, 'slug');
    const code = conv.str(fm, 'code');
    const place = conv.placement(code, conv.str(fm, 'module'), conv.str(fm, 'track'));
    if (conv.str(fm, 'section') !== 'Finance') throw new Error(`${file}: section is not Finance`);
    if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(slug) || slug.length > 80) throw new Error(`${file}: bad slug ${slug}`);
    if (conv.str(fm, 'url') !== `https://dikagustiana.com/finance/fundamentals/${slug}`) {
      throw new Error(`${file}: url ${conv.str(fm, 'url')} is not the canonical address of ${slug}`);
    }
    if (seenSlugs.has(slug)) throw new Error(`${file}: slug ${slug} twice in the batch`);
    if (seenStubs.has(place.stubCode)) throw new Error(`${file}: stub ${place.stubCode} twice in the batch`);
    seenSlugs.add(slug);
    seenStubs.add(place.stubCode);

    // Title and deck go to their columns; the body starts at "In brief".
    const stripped = conv.stripHeader(body, title, deck);
    const paths = conv.stripLocalPaths(stripped);
    // The path rule removes words and folder names, never a figure of the essay.
    const removedNumbers = conv.multisetMinus(conv.numbersOf(stripped), conv.numbersOf(paths.text));
    const expectedRemoved = paths.changed.flatMap((c) => conv.numbersOf(c.from.slice(0, c.from.length - c.to.length + 1)));
    if (conv.multisetMinus(removedNumbers, expectedRemoved).length || conv.numbersOf(paths.text).length + removedNumbers.length !== conv.numbersOf(stripped).length) {
      throw new Error(`${file}: the path rule removed numbers ${removedNumbers.join(' ')}`);
    }
    const stars = conv.escapeFormulaStars(paths.text);
    const markdown = stars.text;
    const takeaways = conv.keyTakeaways(markdown);

    const html0 = conv.markdownToHtml(markdown);
    // Canonical through the schema once, as the editor would hold it: the
    // hand-built math node gets the schema's attribute defaults.
    const doc = conv.htmlToDoc(conv.docToHtml(conv.latexFencesToMath(conv.htmlToDoc(html0))));
    const latex = conv.latexFences(markdown);
    if (!isDeepStrictEqual(conv.docMath(doc), latex)) throw new Error(`${file}: equations ${JSON.stringify(latex)} became ${JSON.stringify(conv.docMath(doc))}`);
    const katex = (await import('katex')).default;
    for (const l of latex) katex.renderToString(l, { throwOnError: true, displayMode: true }); // throws on bad LaTeX
    const content = conv.docToHtml(doc);
    if (!isDeepStrictEqual(conv.htmlToDoc(content), doc)) throw new Error(`${file}: HTML ↔ JSON round trip is not stable`);

    // Structure.
    const want = conv.markdownStats(markdown);
    const got = conv.docStats(doc);
    if (!isDeepStrictEqual(want.tables, got.tables)) throw new Error(`${file}: tables ${JSON.stringify(want.tables)} became ${JSON.stringify(got.tables)}`);
    if (want.blockquotes !== got.blockquotes || want.quoteParagraphs !== got.quoteParagraphs) {
      throw new Error(`${file}: blockquotes ${want.blockquotes}/${want.quoteParagraphs} became ${got.blockquotes}/${got.quoteParagraphs}`);
    }
    if (got.hrefs.length) throw new Error(`${file}: unexpected links ${got.hrefs.join(', ')}`);
    const srcHeadings = conv.markdownHeadings(markdown);
    const docHeadings: number[] = [];
    const walk = (n: import('@tiptap/core').JSONContent) => {
      if (n.type === 'heading') docHeadings.push(Number(n.attrs?.level));
      for (const c of n.content ?? []) walk(c);
    };
    walk(doc);
    if (!isDeepStrictEqual(srcHeadings, docHeadings)) throw new Error(`${file}: headings ${srcHeadings} became ${docHeadings}`);

    // Text and numbers: stored document.
    const fromMarkdown = conv.normaliseMarkdown(conv.protectLiteralStars(conv.withoutLatexFences(markdown)));
    const fromDoc = conv.normaliseRendered(conv.docText(doc).replace(/\*/g, conv.STAR));
    const firstDiff = (a: string, b: string) => {
      let i = 0;
      while (i < a.length && a[i] === b[i]) i++;
      return `"${a.slice(Math.max(0, i - 40), i + 40)}" vs "${b.slice(Math.max(0, i - 40), i + 40)}"`;
    };
    if (fromMarkdown !== fromDoc) throw new Error(`${file}: stored text differs at ${firstDiff(fromMarkdown, fromDoc)}`);
    const srcNumbers = conv.numbersOf(conv.normaliseMarkdown(conv.normaliseEol(body)));
    if (!isDeepStrictEqual(conv.numbersOf(fromDoc), conv.numbersOf(fromMarkdown))) throw new Error(`${file}: the conversion changed a number`);
    // Numbers inside equations are covered by the byte-equal LaTeX checks.

    // Text and structure: the page the site renders.
    const page = await renderedPage(content);
    const fromPage = conv.normaliseRendered(page.text.replace(/\*/g, conv.STAR));
    if (fromMarkdown !== fromPage) throw new Error(`${file}: rendered text differs at ${firstDiff(fromMarkdown, fromPage)}`);
    if (!isDeepStrictEqual(page.math, latex)) throw new Error(`${file}: rendered equations ${JSON.stringify(page.math)} ≠ source`);
    const expectCensus = {
      h1: srcHeadings.filter((h) => h === 1).length,
      h2: srcHeadings.filter((h) => h === 2).length,
      h3: srcHeadings.filter((h) => h === 3).length,
      h4plus: srcHeadings.filter((h) => h >= 4).length,
      tables: want.tables.length,
      rows: want.tables.reduce((n, t) => n + t.rows, 0),
      blockquotes: want.blockquotes,
      links: 0,
    };
    if (!isDeepStrictEqual(expectCensus, page.census)) {
      throw new Error(`${file}: rendered census ${JSON.stringify(page.census)} ≠ source ${JSON.stringify(expectCensus)}`);
    }

    const presentation = {
      deck,
      genre: null,
      author_bio: null,
      references: [],
      hero_caption: null,
      key_takeaways: takeaways,
      revision_note: null,
    };
    const conversions = [
      raw.includes('\r') ? 'line endings CRLF → LF' : null,
      `H1 title → title; italic deck → snippet and presentation.deck (both removed from the body)`,
      `In brief: kept in the body; its ${takeaways.length} bullets copied to presentation.key_takeaways (emphasis marks dropped there)`,
      `markdown → TipTap (app schema): ## → h2, ### → h3, unchanged`,
      `${want.tables.length} tables, ${want.blockquotes} blockquotes as blocks of the same kind`,
      paths.changed.length ? `owner rule of 12 Dec 2026, _referensi path removed and file name kept, ${paths.changed.length}×: ${paths.changed.map((c) => `${c.from} → ${c.to}`).join(', ')}` : null,
      stars.escaped.length ? `literal * escaped in ${stars.escaped.length} bold formula line(s) so it prints as typed: ${stars.escaped.map((l) => JSON.stringify(l.slice(0, 40))).join(', ')}` : null,
      latex.length ? `${latex.length} \`\`\`latex fences → display equations (blockMath, KaTeX), LaTeX source byte-identical` : null,
    ].filter(Boolean) as string[];

    rows.push({
      file,
      no: file.slice(0, 2),
      source_md5: md5(raw),
      code,
      stub_code: place.stubCode,
      module_slug: place.moduleSlug,
      finance_order: place.order,
      slug,
      url: `/finance/fundamentals/${slug}`,
      title,
      snippet: deck,
      author: conv.str(fm, 'author'),
      read_time: conv.str(fm, 'read_time'),
      author_status: conv.str(fm, 'status'),
      content,
      content_md5: md5(content),
      content_json: doc,
      presentation,
      words: fromMarkdown.split(' ').length,
      numbers: srcNumbers.length,
      headings: { h2: expectCensus.h2, h3: expectCensus.h3 },
      tables: want.tables,
      blockquotes: want.blockquotes,
      equations: latex.length,
      local_paths: paths.changed,
      rendered: page.census,
      conversions,
      change_summary: `Imported from Finance essays 10–33 of 11 Dec 2026 (${file}, author's label "${conv.str(fm, 'status')}"). Format conversions only: ${conversions.join('; ')}.`,
    });
  }

  // ---- SQL ------------------------------------------------------------------
  const codes = rows.map((r) => quoted(r.stub_code)).join(', ');
  const slugs = rows.map((r) => quoted(r.slug)).join(', ');
  writeFileSync(join(out, 'sql', '00-preflight.sql'), `-- Read-only. Run before any NN-*.sql and read every row.
-- Expect: one row per code, section finance, the module and order listed,
-- published false, content_len null or 0, presentation null.
select e.code, e.id, e.slug, e.title, e.section, m.slug as module_slug, e.finance_order,
       e.published, e.status, length(e.content) as content_len, md5(e.content) as content_md5,
       e.content_json is not null as has_json, e.presentation, e.date, e.updated_at
  from public.essays e left join public.finance_modules m on m.id = e.module_id
 where e.code in (${codes})
 order by e.code;

-- Expect zero rows: a target slug held by a row other than its own stub.
select e.code, e.slug, e.section, e.published
  from public.essays e
 where e.slug in (${slugs})
   and e.code is distinct from (case e.slug ${rows.map((r) => `when ${quoted(r.slug)} then ${quoted(r.stub_code)}`).join(' ')} end);
`);

  rows.forEach((r) => {
    writeFileSync(join(out, 'sql', `${r.no}-${r.slug}.sql`), fillSql(r));
  });

  writeFileSync(join(out, 'sql', '99-verify.sql'), `-- Read-only.
select e.code, e.slug, e.title, e.published, e.status, m.slug as module_slug, e.finance_order,
       md5(e.content) as content_md5, length(e.content) as content_len,
       jsonb_array_length(e.presentation->'key_takeaways') as takeaways,
       (select max(revision_no) from public.essay_revisions r where r.essay_id = e.id and r.change_type = 'migration') as migration_rev
  from public.essays e left join public.finance_modules m on m.id = e.module_id
 where e.code in (${codes})
 order by e.code;
-- Expected content_md5 per code:
${rows.map((r) => `--   ${r.stub_code}  ${r.content_md5}  ${r.slug}`).join('\n')}

-- What an anonymous visitor can read of these rows (expect 0 while drafts).
begin;
set local role anon;
select count(*) as anon_visible from public.essays where code in (${codes}) or slug in (${slugs});
rollback;
`);

  const strip = (r: Record<string, unknown>) => {
    const { content, content_json, ...rest } = r;
    void content; void content_json;
    return rest;
  };
  writeFileSync(join(out, 'report.json'), JSON.stringify(rows.map(strip), null, 1));
  writeFileSync(join(out, 'payload.json'), JSON.stringify(rows, null, 1));
  const lines = [
    '| No | stub | slug | words | numbers | h2/h3 | tables | blockquotes | rendered h2/h3/tables/rows/bq | paths stripped | source md5 | content md5 |',
    '|---|---|---|---|---|---|---|---|---|---|---|---|',
    ...rows.map((r) => {
      const h = r.headings as { h2: number; h3: number };
      const p = r.rendered as Record<string, number>;
      return `| ${r.no} | ${r.stub_code} | ${r.slug} | ${r.words} | ${r.numbers} | ${h.h2}/${h.h3} | ${(r.tables as unknown[]).length} | ${r.blockquotes} | ${p.h2}/${p.h3}/${p.tables}/${p.rows}/${p.blockquotes} | ${(r.local_paths as unknown[]).length} | ${r.source_md5} | ${r.content_md5} |`;
    }),
  ];
  writeFileSync(join(out, 'report.md'), lines.join('\n') + '\n');
  console.log(lines.join('\n'));
  console.log(`\n${rows.length} essays converted and checked; SQL in ${join(out, 'sql')}`);
}

/**
 * Bodies this import wrote earlier and handed to the owner, by stub: a stub
 * holding exactly one of these may be overwritten by the current output (the
 * md5 names the whole body, so nothing hand-edited since matches). The
 * 11 Dec 2026 SQL for essay 29 predates the owner's path rule of 12 Dec.
 */
const SUPERSEDES: Readonly<Record<string, readonly string[]>> = {
  'ff-11-01': ['fb8eac32197a1e01ca93025a06791ec3'],
};

function fillSql(r: Record<string, unknown>): string {
  const code = quoted(r.stub_code);
  const superseded = (SUPERSEDES[String(r.stub_code)] ?? []).map(quoted).join(', ') || "''";
  return `-- ${r.file} → stub ${r.stub_code} (${r.module_slug}, order ${r.finance_order}) → /finance/fundamentals/${r.slug}
-- Fills a draft. Never sets published, status or date. Aborts with no change on any guard.
begin;

create temp table _fi on commit drop as select
  ${quoted(r.slug)}::text as slug,
  ${literal(String(r.title), 't')}::text as title,
  ${literal(String(r.snippet), 's')}::text as snippet,
  ${quoted(r.author)}::text as author,
  ${quoted(r.read_time)}::text as read_time,
  ${literal(String(r.content), 'c')}::text as content,
  ${literal(JSON.stringify(r.content_json), 'j')}::jsonb as content_json,
  ${literal(JSON.stringify(r.presentation), 'p')}::jsonb as presentation,
  ${literal(String(r.change_summary), 'm')}::text as change_summary;

do $guard$
declare s record; n int; f record;
begin
  select * into f from _fi;
  if md5(f.content) <> ${quoted(r.content_md5)} then raise exception 'payload damaged in transit (content md5)'; end if;
  select count(*) into n from public.essays where code = ${code};
  if n <> 1 then raise exception 'stub ${r.stub_code}: % rows', n; end if;
  select e.*, m.slug as module_slug into s
    from public.essays e left join public.finance_modules m on m.id = e.module_id where e.code = ${code};
  if s.section <> 'finance' then raise exception 'stub ${r.stub_code} is in section %', s.section; end if;
  if s.module_slug is distinct from ${quoted(r.module_slug)} then raise exception 'stub ${r.stub_code} is in module %', s.module_slug; end if;
  if s.finance_order is distinct from ${Number(r.finance_order)} then raise exception 'stub ${r.stub_code} has order %', s.finance_order; end if;
  if s.published is true or s.status = 'published' then raise exception 'stub ${r.stub_code} is published; not touching it'; end if;
  if coalesce(s.content, '') <> '' and s.content <> f.content and md5(s.content) not in (${superseded}) then raise exception 'stub ${r.stub_code} already has other content (md5 %)', md5(s.content); end if;
  if s.presentation is not null and s.presentation <> '{}'::jsonb and s.presentation <> f.presentation and md5(coalesce(s.content, '')) not in (${superseded}) then raise exception 'stub ${r.stub_code} already has other presentation'; end if;
  if exists (select 1 from public.essays where slug = f.slug and id <> s.id) then raise exception 'slug % is taken by another row', f.slug; end if;
end
$guard$;

with up as (
  update public.essays e set
    slug = f.slug, title = f.title, snippet = f.snippet, author = f.author, read_time = f.read_time,
    content = f.content, content_json = f.content_json, presentation = f.presentation
  from _fi f
  where e.code = ${code} and e.published is not true
    and (e.slug, e.title, e.snippet, e.author, e.read_time, e.content, e.content_json, e.presentation)
        is distinct from (f.slug, f.title, f.snippet, f.author, f.read_time, f.content, f.content_json, f.presentation)
  returning e.id, e.title, e.snippet, e.status
), rev as (
  insert into public.essay_revisions (essay_id, revision_no, change_type, title, snippet, content_json, status, change_summary, changed_by)
  select up.id, coalesce((select max(x.revision_no) from public.essay_revisions x where x.essay_id = up.id), 0) + 1, 'migration',
         up.title, up.snippet, f.content_json, up.status, f.change_summary, null
    from up, _fi f
  returning essay_id, revision_no
)
select ${code} as code, up.id, rev.revision_no, 'updated' as result from up join rev on rev.essay_id = up.id;

commit;
`;
}

// The schema's imports start a Supabase client whose timers would keep the
// process alive, so the outcome ends it.
main().then(
  () => process.exit(0),
  (error) => {
    console.error(error instanceof Error ? error.message : error);
    process.exit(1);
  },
);
