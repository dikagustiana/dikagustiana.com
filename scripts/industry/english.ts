import { readFileSync } from 'node:fs';
import type { original } from './preview';

export const volumes = [
  ['Q', 'The Big Questions'],
  ['P', 'Inside the Factory'],
  ['T', 'Technology & Industrial Learning'],
  ['E', 'Energy & Industrialisation'],
  ['I', 'Infrastructure & Logistics'],
  ['F', 'Food & Agriculture'],
  ['M', 'The Political Economy of Industrialisation'],
];

export function parseEssays(markdown: string) {
  const essays = Array.from(
    markdown.matchAll(/^## ([QPTEIFM]\d+)\. (.+)\r?\n\s*_([^\n]+)_\s*$/gm),
    ([, code, title, subtitle]) => ({ code, title, subtitle }),
  );
  if (essays.length !== 49 || new Set(essays.map((e) => e.code)).size !== essays.length)
    throw new Error('Expected 49 unique essay outlines with subtitles.');
  return essays;
}

export function english(doc: ReturnType<typeof original>, glossary: string, outline: string) {
  const dictionary = JSON.parse(readFileSync(glossary, 'utf8'));
  const essays = parseEssays(readFileSync(outline, 'utf8'));
  const runtime = readFileSync('scripts/industry/english-runtime.js', 'utf8');
  const style = readFileSync('scripts/industry/reading.css', 'utf8').replace(/\r\n/g, '\n');
  const payload = JSON.stringify({ dictionary, essays, volumes });
  // Keep all source identifiers, formulae, routing and event delegation intact.
  const js = doc.js
    .replace("toLocaleDateString('id-ID'", "toLocaleDateString('en-GB'")
    .replace(
      'function notesPage(){',
      "function notesPage(){return headingD(3,'How Indonesia makes things, what it learns in the process, and who benefits when a new factory opens.')+industryEnglish.index()} function originalNotes(){",
    )
    .replace(
      "const tl=s=>String(s).split(' · ').map(x=>uNM[x]||x).join(' · ');",
      'const tl=s=>String(s);',
    )
    .replace(
      '[x.r.l,tl(x.r.l),x.r.note,x.grp,x.r.unit]',
      "[x.r.l,tl(x.r.l),x.r.note,x.grp,x.r.unit,industryEnglish.text(x.r.l),industryEnglish.text(x.grp||'')]",
    )
    .replaceAll('<is><t>${esc(x)}</t></is>', '<is><t>${esc(industryEnglish.text(String(x)))}</t></is>')
    .replace('class="cEn"><span>${d.en}</span>', 'class="cEn"><span></span>')
    .replace('class="cEn">${d.who||d.en}', 'class="cEn">${d.who}')
    .replace(
      'd.id,d.name,d.en,d.root',
      'd.id,d.name,d.en,industryEnglish.text(d.name),industryEnglish.text(d.drv),d.root',
    );
  return {
    ...doc,
    html: doc.html
      .replace('lang="id"', 'lang="en-GB"')
      .replace('</head>', '<style>' + style + '</style></head>'),
    js:
      'const industryEnglish=(' + runtime + ')(' + payload + ');\n' + js + '\nindustryEnglish.start();',
  };
}
