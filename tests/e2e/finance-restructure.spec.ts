import { expect, test, type Page, type Route } from '@playwright/test';
import { mockSupabase } from './mockSupabase';

/**
 * docs/prd/finance-restructure §4 Tests and docs/prd/industry-blueprints §1–§2, §8, in the browser over the
 * production bundle (playwright.config.ts: a dead Supabase URL, every call intercepted here): the cards on
 * /finance (five until a blueprint is published, six after), the old Capital in Motion addresses
 * redirecting, and the admin side of Industry Blueprints end to end: a version added only with both
 * attestations, its plan file going to a new key, publishing it, and the card appearing.
 *
 * Toolkits retired into Industry Blueprints (§2); /finance/toolkits now redirects (blueprints.spec.ts).
 * R2 is a stand-in host (r2.test) served by the test; the real bucket, the edge function and the database
 * are never reached. supabase/tests/industry_blueprints.sql covers the database's refusals.
 */

const R2 = 'https://r2.test';
const XLSX = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet';
const SECTIONS = [
  ['fundamentals', 'Fundamentals'],
  ['strategic-finance', 'Strategic Finance'],
  ['planning', 'Planning & Forecasting'],
  ['analytics', 'Financial Analytics'],
  ['capital-allocation', 'Capital Allocation'],
].map(([slug, title], i) => ({ id: `s${i + 1}`, slug, title, description: `${title}.`, icon: 'X', sort_order: i + 1 }));

async function base(page: Page, tables: Record<string, unknown[]> = {}) {
  await page.route('**/fonts.googleapis.com/**', (r) => r.fulfill({ status: 200, body: '' }));
  await page.route('**/fonts.gstatic.com/**', (r) => r.abort());
  await mockSupabase(page, { tables: { finance_sections: SECTIONS, ...tables } });
}

const VERSION = {
  id: 'v1', code: 'PRD-06', version: '1.0', content_sha256: 'a'.repeat(64), xlsx_r2_path: null, changelog: null,
  checks: { no_client_data: true, verify_financial_model: true }, published_at: '2026-12-16T05:00:00Z',
};
/** PRD-06 as the admin registers it: the index's names, every tab ready, not yet published. */
const REGISTERED = {
  code: 'PRD-06', name_id: 'Unggas dan telur', name_en: 'Poultry and eggs', group: 'Produksi', stage_count: 6, idx_ic_codes: [],
  process_status: 'ready', plan_status: 'ready', contribution_status: 'ready', published: false, current_version: null,
  created_at: '2026-12-16T00:00:00Z', updated_at: '2026-12-16T00:00:00Z', blueprint_versions: [] as unknown[], blueprint_modules: [] as unknown[],
};
/** The same, published at an attested version, as RLS hands it to a reader. */
const PUBLISHED = { ...REGISTERED, published: true, current_version: '1.0', blueprint_versions: [VERSION] };

test.describe('/finance', () => {
  test('five cards while no blueprint is published; /finance/blueprints still opens', async ({ page }) => {
    await base(page, { blueprints: [] });
    await page.goto('/finance');
    const cards = page.locator('main [data-finance-card]');
    await expect(cards.locator('h3')).toHaveText([
      'Fundamentals', 'Strategic Finance', 'Planning & Forecasting', 'Financial Analytics', 'Finance in Action',
    ]);
    await expect(page.locator('main a[href="/finance/blueprints"]')).toHaveCount(0);
    await page.goto('/finance/blueprints');
    await expect(page.getByRole('heading', { level: 1, name: 'Industry Blueprints' })).toBeVisible();
    await expect(page.getByText(/page not found|doesn.t exist/i)).toHaveCount(0);
  });

  test('six cards once one is published; every link opens a page, not the 404', async ({ page }) => {
    await base(page, { blueprints: [PUBLISHED] });
    await page.goto('/finance');
    const cards = page.locator('main [data-finance-card]');
    await expect(cards).toHaveCount(6);
    await expect(cards.locator('h3')).toHaveText([
      'Fundamentals', 'Strategic Finance', 'Planning & Forecasting', 'Financial Analytics', 'Finance in Action', 'Industry Blueprints',
    ]);
    await expect(cards.nth(5)).toContainText('Cetak biru per sub-industri: bagaimana nilai tercipta, rencana bisnisnya, dan kontribusi per produk.');
    const hrefs = await cards.evaluateAll((cs) => [
      ...new Set(cs.flatMap((c) => (c.matches('a') ? [c] : [...c.querySelectorAll('a')]).map((a) => a.getAttribute('href')!))),
    ]);
    expect(hrefs).toEqual(expect.arrayContaining([
      '/finance/finance-in-action', '/finance/finance-in-action/capital-in-motion', '/finance/finance-in-action#company-models', '/finance/blueprints',
    ]));
    // The tracks' pages read their row with maybeSingle, which the mock answers "no rows"; the four links
    // added here are the ones to open (unit tests resolve every card's link against the route table).
    for (const href of hrefs.filter((h) => !/^\/finance\/(fundamentals|strategic-finance|planning|analytics)$/.test(h))) {
      await page.goto(href);
      await expect(page.getByRole('heading', { level: 1 })).toBeVisible();
      await expect(page.getByText(/page not found|doesn.t exist/i)).toHaveCount(0);
    }
  });
});

test.describe('old Capital in Motion addresses', () => {
  for (const [from, to] of [
    ['/finance/capital-allocation', '/finance/finance-in-action/capital-in-motion'],
    ['/finance/capital-allocation/commodity-windfall', '/finance/finance-in-action/capital-in-motion/commodity-windfall'],
    ['/finance/capital-in-motion/commodity-windfall', '/finance/finance-in-action/capital-in-motion/commodity-windfall'],
    ['/finance/finance-in-motion', '/finance/finance-in-action/capital-in-motion'],
  ]) {
    test(`${from} lands on ${to}, replacing the history entry`, async ({ page }) => {
      await base(page);
      await page.goto('/');
      await page.goto(from);
      await expect(page).toHaveURL(to);
      await expect(page.getByRole('heading', { level: 1 })).toBeVisible();
      // Back goes to the page before, not to the old address (a replace, not a push).
      await page.goBack();
      await expect(page).toHaveURL('/');
    });
  }
});

/** A signed-in admin: a stored session and the admin role row. */
async function asAdmin(page: Page) {
  await page.addInitScript(() => {
    const now = Math.floor(Date.now() / 1000);
    const user = { id: '00000000-0000-0000-0000-000000000001', aud: 'authenticated', role: 'authenticated', email: 'tester@example.com', app_metadata: {}, user_metadata: {} };
    localStorage.setItem('sb-127-auth-token', JSON.stringify({ access_token: 'mock-access-token', token_type: 'bearer', expires_in: 3600, expires_at: now + 3600, refresh_token: 'r', user }));
  });
  await page.route('**/rest/v1/user_roles**', (r) => r.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ role: 'admin' }) }));
}

test.describe('Industry Blueprints admin', () => {
  test('a version is added only with both attestations, its file goes to a new key, publishing it opens the card', async ({ page }) => {
    await base(page);
    await asAdmin(page);
    // The database as the admin sees it: one registered row; the writes change it as PostgREST would.
    const row = structuredClone(REGISTERED);
    const writes: { table: string; method: string; body: unknown }[] = [];
    await page.route('**/rest/v1/blueprints**', async (route: Route) => {
      const req = route.request();
      if (req.method() === 'GET') {
        const url = new URL(req.url());
        const rows = url.searchParams.get('published') === 'eq.true' ? (row.published ? [row] : []) : [row];
        const single = (req.headers()['accept'] ?? '').includes('vnd.pgrst.object');
        return route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(single ? rows[0] ?? null : rows) });
      }
      const body = req.postDataJSON();
      writes.push({ table: 'blueprints', method: req.method(), body });
      Object.assign(row, body);
      return route.fulfill({ status: 204, body: '' });
    });
    await page.route('**/rest/v1/blueprint_versions**', async (route) => {
      const body = route.request().postDataJSON();
      writes.push({ table: 'blueprint_versions', method: route.request().method(), body });
      const v = { id: 'v1', ...body, published_at: '2026-12-16T05:00:00Z' };
      row.blueprint_versions.push(v);
      return route.fulfill({ status: 201, contentType: 'application/json', body: JSON.stringify(v) });
    });
    let fnBody: Record<string, unknown> | null = null;
    await page.route('**/functions/v1/blueprint-file', async (route) => {
      fnBody = route.request().postDataJSON();
      const key = `blueprints/${fnBody!.code}/${fnBody!.version}/${fnBody!.code}-v${fnBody!.version}.xlsx`;
      return route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ ok: true, key, url: `${R2}/${key}?X-Amz-Signature=x` }) });
    });
    const puts: string[] = [];
    await page.route(`${R2}/**`, (route) => {
      puts.push(`${route.request().method()} ${new URL(route.request().url()).pathname}`);
      return route.fulfill({ status: 200, body: '' });
    });

    await page.goto('/admin/blueprints');
    await expect(page.getByRole('heading', { level: 1, name: 'Industry Blueprints' })).toBeVisible();
    await page.getByRole('button', { name: 'Show PRD-06 versions' }).click();
    const form = page.getByRole('form', { name: 'Add a version of PRD-06' });
    const add = form.getByRole('button', { name: 'Add version' });
    await form.getByLabel('Version').fill('1.0');
    await form.getByLabel('Business plan file').setInputFiles({ name: 'PRD-06 plan.xlsx', mimeType: XLSX, buffer: Buffer.from('PK test workbook') });
    await expect(add).toBeDisabled();
    await form.getByRole('checkbox', { name: /no SAMB Group or client data/ }).check();
    await expect(add).toBeDisabled();
    await form.getByRole('checkbox', { name: /passed verify-financial-model/ }).check();
    await expect(add).toBeEnabled();
    await add.click();

    await expect.poll(() => writes.length).toBe(1);
    expect(fnBody).toMatchObject({ action: 'upload', code: 'PRD-06', version: '1.0', contentType: XLSX });
    expect(puts).toEqual(['PUT /blueprints/PRD-06/1.0/PRD-06-v1.0.xlsx']);
    expect(writes[0]).toMatchObject({
      table: 'blueprint_versions', method: 'POST',
      body: { code: 'PRD-06', version: '1.0', xlsx_r2_path: 'blueprints/PRD-06/1.0/PRD-06-v1.0.xlsx', checks: { no_client_data: true, verify_financial_model: true } },
    });
    expect((writes[0].body as { content_sha256: string }).content_sha256).toMatch(/^[0-9a-f]{64}$/);

    await page.getByRole('button', { name: 'Publish v1.0' }).click();
    await expect.poll(() => writes.length).toBe(2);
    expect(writes[1]).toMatchObject({ table: 'blueprints', method: 'PATCH', body: { current_version: '1.0', published: true } });

    await page.goto('/finance/blueprints');
    await expect(page.getByTestId('bp-card-PRD-06')).toHaveAttribute('data-linked', 'true');
    await expect(page.getByTestId('bp-card-PRD-06')).toHaveAttribute('href', '/finance/blueprints/PRD-06');
  });
});
