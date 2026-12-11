// @vitest-environment node
/**
 * api/mcp.ts end to end over the MCP wire format, against a stubbed PostgREST.
 * Asserts: the six tools are listed, every essay read carries published=eq.true,
 * reference annotations never reach the reader, the model workpaper is never
 * selected, and errors come back as tool errors rather than HTTP failures.
 */
import { describe, expect, it } from 'vitest';
import { handle } from '../../api/mcp';
import { SiteReader } from '../../api/_lib/site';

const ESSAY = {
  slug: 'cost-of-capital',
  title: 'Cost of Capital in Indonesia',
  snippet: 'Why the hurdle rate is higher than it looks.',
  section: 'finance',
  phase: null,
  finance_section: 'fundamentals',
  fsli_slug: null,
  topic: null,
  date: '2026-11-01',
  read_time: '9 min',
  updated_at: '2026-11-02T00:00:00Z',
  finance_modules: { slug: 'm01', title: 'M01 Valuation', track_slug: 'fundamentals' },
  author: 'Dika Gustiana',
  content:
    '<h2>Intro</h2><p>The rate is <span data-type="inline-math" data-latex="r_f + \\beta"></span> [1].</p>' +
    '<table><tr><th>A</th><th>B</th></tr><tr><td>1</td><td>2</td></tr></table>' +
    '<h2>References</h2><ol><li><p>Damodaran (2023). Investment Valuation. VERIFIED: every quotation was checked against the PDF on disk.</p></li>' +
    '<li><p>Some lost paper. UNAVAILABLE: the file on disk is damaged.</p></li></ol>',
  presentation: {
    deck: 'A deck line.',
    key_takeaways: ['One', 'Two'],
    references: [{ label: 'Damodaran (2023). VERIFIED: checked.', url: 'https://example.com' }],
  },
  learning_outcomes: null,
  prerequisites: null,
};

function stubFetch(log: string[]) {
  return (async (input: RequestInfo | URL) => {
    const url = decodeURIComponent(String(input));
    log.push(url);
    const body = (v: unknown) => new Response(JSON.stringify(v), { status: 200, headers: { 'content-type': 'application/json' } });
    if (url.includes('/essays?') && url.includes('slug=eq.missing')) return body([]);
    if (url.includes('/essays?') && url.includes('slug=eq.')) return body([ESSAY]);
    if (url.includes('/essays?') && url.includes('select=section,phase,module_id')) return body([{ section: 'finance', phase: null, module_id: 'mod-1' }]);
    if (url.includes('/essays?')) return body([ESSAY]);
    if (url.includes('/sections?')) return body([{ slug: 'finance', name: 'Finance', manifesto: null, is_active: true }]);
    if (url.includes('/finance_sections?')) return body([{ slug: 'fundamentals', title: 'Fundamentals', description: null }]);
    if (url.includes('/finance_modules?')) return body([{ id: 'mod-1', slug: 'm01', title: 'M01 Valuation', track_slug: 'fundamentals', thesis: null }]);
    if (url.includes('/model_packages?') && url.includes('ticker')) {
      return url.includes('eq.PTBA')
        ? body([{ meta: { ticker: 'PTBA', name: 'Bukit Asam' }, unitEconomics: { lines: [] }, peerBand: [] }])
        : body([]);
    }
    if (url.includes('/model_packages?')) return body([{ meta: { ticker: 'PTBA', name: 'Bukit Asam', subIndustry: 'A111', version: 'PTBA-2026Q2-r1', asOf: { latestQuarter: '2026Q2' } } }]);
    if (url.includes('fail')) return new Response('{}', { status: 500 });
    return new Response('{}', { status: 404 });
  }) as typeof fetch;
}

async function rpc(reader: SiteReader, method: string, params: Record<string, unknown> = {}) {
  const res = await handle(
    new Request('https://www.dikagustiana.com/api/mcp', {
      method: 'POST',
      headers: { 'content-type': 'application/json', accept: 'application/json, text/event-stream', 'mcp-protocol-version': '2025-06-18' },
      body: JSON.stringify({ jsonrpc: '2.0', id: 1, method, params }),
    }),
    reader,
  );
  expect(res.status).toBe(200);
  return (await res.json()) as { result: any; error?: unknown };
}

const call = async (reader: SiteReader, name: string, args: Record<string, unknown> = {}) =>
  (await rpc(reader, 'tools/call', { name, arguments: args })).result;

describe('dikagustiana.com MCP', () => {
  const log: string[] = [];
  const reader = new SiteReader({ supabaseUrl: 'https://x.supabase.co', key: 'anon', fetch: stubFetch(log) });

  it('initializes and lists the six tools', async () => {
    const init = await rpc(reader, 'initialize', {
      protocolVersion: '2025-06-18',
      capabilities: {},
      clientInfo: { name: 'test', version: '0' },
    });
    expect(init.result.serverInfo.name).toBe('dikagustiana.com');
    const tools = (await rpc(reader, 'tools/list')).result.tools.map((t: { name: string }) => t.name).sort();
    expect(tools).toEqual(['get_company_model', 'get_essay', 'list_company_models', 'list_recent_essays', 'list_sections', 'search_essays']);
  });

  it('reads an essay as Markdown without the reference annotations', async () => {
    const r = await call(reader, 'get_essay', { slug: 'cost-of-capital' });
    expect(r.isError).toBeFalsy();
    const essay = JSON.parse(r.content[0].text);
    expect(essay.url).toBe('https://www.dikagustiana.com/finance/fundamentals/cost-of-capital');
    expect(essay.bodyMarkdown).toContain('## Intro');
    expect(essay.bodyMarkdown).toContain('$r_f + \\beta$');
    expect(essay.bodyMarkdown).toContain('| A | B |');
    expect(essay.bodyMarkdown).toContain('Damodaran (2023). Investment Valuation.');
    expect(essay.bodyMarkdown).not.toMatch(/VERIFIED|UNAVAILABLE/);
    expect(essay.bodyMarkdown).not.toContain('Some lost paper');
    expect(JSON.stringify(essay.references)).not.toMatch(/VERIFIED/);
    expect(essay.keyTakeaways).toEqual(['One', 'Two']);
  });

  it('only ever asks for published essays', async () => {
    log.length = 0;
    await call(reader, 'search_essays', { query: 'capital, (rate)' });
    await call(reader, 'list_recent_essays', {});
    await call(reader, 'list_sections', {});
    const essayReads = log.filter((u) => u.includes('/essays?'));
    expect(essayReads.length).toBeGreaterThan(0);
    for (const u of essayReads) expect(u).toContain('published=eq.true');
  });

  it('serves models without the workpaper', async () => {
    log.length = 0;
    const list = JSON.parse((await call(reader, 'list_company_models')).content[0].text);
    expect(list[0]).toMatchObject({ ticker: 'PTBA', url: 'https://www.dikagustiana.com/finance/finance-in-action/ptba' });
    const one = await call(reader, 'get_company_model', { ticker: 'ptba' });
    expect(one.isError).toBeFalsy();
    expect(JSON.parse(one.content[0].text).meta.ticker).toBe('PTBA');
    for (const u of log) expect(u).not.toContain('workpaper');
    const bad = await call(reader, 'get_company_model', { ticker: 'ptba', parts: ['workpaper'] });
    expect(bad.isError).toBe(true);
  });

  it('answers a missing essay or model as a tool error', async () => {
    expect((await call(reader, 'get_essay', { slug: 'missing' })).isError).toBe(true);
    expect((await call(reader, 'get_company_model', { ticker: 'ZZZZ' })).isError).toBe(true);
  });

  it('answers a browser GET with a description', async () => {
    const res = await handle(new Request('https://www.dikagustiana.com/api/mcp'), reader);
    expect(res.status).toBe(200);
    expect((await res.json()).access).toContain('read-only');
  });
});
