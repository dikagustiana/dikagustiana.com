/**
 * The Finance essay import (scripts/finance-import): what differs from the
 * accounting import it builds on. Fixtures are small inline stand-ins; the
 * essays themselves are unpublished prose and are not in the repo.
 */
import { describe, it, expect } from 'vitest';
import {
  STAR,
  docMath,
  docText,
  docToHtml,
  escapeFormulaStars,
  htmlToDoc,
  keyTakeaways,
  latexFences,
  latexFencesToMath,
  markdownToHtml,
  normaliseEol,
  normaliseMarkdown,
  normaliseRendered,
  placement,
  protectLiteralStars,
  withoutLatexFences,
} from '../../scripts/finance-import/convert';

describe('placement: essay code → curriculum stub', () => {
  it('maps the module label to its ordinal, not its number', () => {
    expect(placement('fu-05-01', 'T1-M05 Firm Valuation', 'Fundamentals')).toEqual({ moduleSlug: 't1-m05', stubCode: 'ff-05-01', order: 1 });
    expect(placement('fu-08a-02', 'T1-M08A Construction', 'Fundamentals').stubCode).toBe('ff-08-02');
    expect(placement('fu-08b-01', 'T1-M08B Ratios', 'Fundamentals').stubCode).toBe('ff-09-01');
    // The trap: fu-09-01 is the three-statement model, ff-09-01 is DuPont.
    expect(placement('fu-09-01', 'T1-M09 Cash Flow Analysis', 'Fundamentals').stubCode).toBe('ff-10-01');
    expect(placement('fu-11-03', 'T1-M11 Capital Budgeting', 'Fundamentals')).toEqual({ moduleSlug: 't1-m11', stubCode: 'ff-12-03', order: 3 });
  });

  it('refuses a code and module that disagree, or another track', () => {
    expect(() => placement('fu-09-01', 'T1-M10 Working Capital', 'Fundamentals')).toThrow(/disagree/);
    expect(() => placement('fu-05-01', 'T1-M05 Firm Valuation', 'Analytics')).toThrow(/Fundamentals/);
  });
});

describe('keyTakeaways', () => {
  const bullets = '- One **bold** claim.\n- Two *italic* claims.\n- Three.';
  it('reads In brief closed by a rule', () => {
    expect(keyTakeaways(`**In brief**\n\n${bullets}\n\n---\n\n## Next`)).toEqual(['One bold claim.', 'Two italic claims.', 'Three.']);
  });
  it('reads In brief closed by the first heading (no rule)', () => {
    expect(keyTakeaways(`**In brief**\n\n${bullets}\n\n## Next`)).toHaveLength(3);
  });
  it('refuses fewer than three', () => {
    expect(() => keyTakeaways('**In brief**\n\n- One.\n- Two.\n\n---\n')).toThrow(/3/);
  });
});

describe('literal asterisks', () => {
  it('escapes a symbol star inside a bold formula line, and only there', () => {
    const md = '> **x_1* = 0.144 / 0.168 = 0.857**\n\nSome *italic* prose.\n\n> **s\\* = 3.42**';
    const { text, escaped } = escapeFormulaStars(md);
    expect(escaped).toEqual(['x_1* = 0.144 / 0.168 = 0.857']);
    expect(text).toContain('> **x_1\\* = 0.144');
    expect(text).toContain('Some *italic* prose.');
    expect(text).toContain('> **s\\* = 3.42**');
    // Rendered, the star is where the author typed it, and nothing strays.
    const rendered = normaliseRendered(docText(htmlToDoc(markdownToHtml(text))));
    expect(rendered).toContain('x_1* = 0.144 / 0.168 = 0.857');
    expect(rendered).not.toMatch(/0\.857\*/);
  });

  it('compares literal stars instead of dropping them', () => {
    const md = 'Megawatts (=672+0.5*55), file `yahoo_*_1d.json`, s\\* and *emphasis*.';
    const expected = normaliseMarkdown(protectLiteralStars(md));
    const got = normaliseRendered(docText(htmlToDoc(markdownToHtml(md))).replace(/\*/g, STAR));
    expect(got).toBe(expected);
    expect(expected.split(STAR)).toHaveLength(4);
  });
});

describe('display equations', () => {
  const md = 'Before.\n\n```latex\nr_E = r_A + (r_A - r_D)\\,\\frac{D}{E}\n```\n\nAfter.';
  it('turns a latex fence into blockMath with the source byte for byte', () => {
    expect(latexFences(md)).toEqual(['r_E = r_A + (r_A - r_D)\\,\\frac{D}{E}']);
    const doc = htmlToDoc(docToHtml(latexFencesToMath(htmlToDoc(markdownToHtml(md)))));
    expect(docMath(doc)).toEqual(latexFences(md));
    expect(htmlToDoc(docToHtml(doc))).toEqual(doc);
    expect(normaliseRendered(docText(doc))).toBe(normaliseMarkdown(withoutLatexFences(md)));
  });
  it('refuses any other code block', () => {
    expect(() => latexFencesToMath(htmlToDoc(markdownToHtml('```python\nx = 1\n```')))).toThrow(/python/);
  });
});

it('normalises CRLF', () => {
  expect(normaliseEol('a\r\nb\rc\n')).toBe('a\nb\nc\n');
});
