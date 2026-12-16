import { expect, test, type Page } from '@playwright/test';
import { mockSupabase } from './mockSupabase';

/**
 * Industry Blueprints in the browser (docs/prd/industry-blueprints §10), over the production bundle with
 * every Supabase call intercepted (playwright.config.ts). PRD-06 is published at an attested v1.0; the
 * content (process, plan, contribution) is the committed JSON, as in production.
 *
 * - the index filters by group and a published card opens its blueprint;
 * - a stage on the cycle map opens its swimlane;
 * - a Plan driver's "Diukur di" link opens Process with that step highlighted, and a Process driver
 *   button opens its Assumptions cell in the Plan;
 * - a typed edit on a green cell recalculates the KPIs, and the scenario cell (1/2/3) moves them;
 * - Kontribusi switches views and reconciles 617.9 to an operating profit of 249.9;
 * - the retired Toolkits addresses land on Industry Blueprints.
 */

const VERSION = {
  id: 'v1', code: 'PRD-06', version: '1.0', content_sha256: 'a'.repeat(64), xlsx_r2_path: null, changelog: null,
  checks: { no_client_data: true, verify_financial_model: true }, published_at: '2026-12-16T05:00:00Z',
};
const ROW = {
  code: 'PRD-06', name_id: 'Unggas dan telur', name_en: 'Poultry and eggs', group: 'Produksi', stage_count: 6, idx_ic_codes: [],
  process_status: 'ready', plan_status: 'ready', contribution_status: 'ready', published: true, current_version: '1.0',
  created_at: '2026-12-16T00:00:00Z', updated_at: '2026-12-16T00:00:00Z', blueprint_versions: [VERSION], blueprint_modules: [],
};

/** As published (docs/prd/industry-blueprints/mockup/DetailPlan): base case, scenario 2. */
const BASE_KPIS = ['Rp 70.1 miliar', 'Rp 6.3 miliar', '14.7%', 'Rp 69.5 miliar', '7.40×', 'Rp 8.2 miliar'];

async function open(page: Page) {
  await page.route('**/fonts.googleapis.com/**', (r) => r.fulfill({ status: 200, body: '' }));
  await page.route('**/fonts.gstatic.com/**', (r) => r.abort());
  await mockSupabase(page);
  // Registered after the general mock, so it wins: the list for the index, the object for maybeSingle.
  await page.route('**/rest/v1/blueprints**', (route) => {
    const single = (route.request().headers()['accept'] ?? '').includes('vnd.pgrst.object');
    return route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(single ? ROW : [ROW]) });
  });
}

const kpis = (page: Page) => page.getByTestId('bp-kpi-value');
const grid = (page: Page) => page.getByRole('grid', { name: /^Sheet model\./ });
const nameBox = (page: Page) => page.getByRole('textbox', { name: 'Cell address' });

test.describe('Industry Blueprints', () => {
  test('the index filters by group; a published card opens its blueprint', async ({ page }) => {
    await open(page);
    await page.goto('/finance/blueprints');
    await expect(page.getByRole('heading', { level: 1, name: 'Industry Blueprints' })).toBeVisible();
    const cards = page.locator('[data-testid^="bp-card-"]');
    await expect(cards).toHaveCount(56);
    await expect(page.getByTestId('bp-card-PRD-06')).toHaveAttribute('data-linked', 'true');
    await expect(page.getByTestId('bp-card-PRD-01')).toHaveAttribute('data-linked', 'false');

    await page.getByRole('button', { name: 'Logistik' }).click();
    await expect(page).toHaveURL('/finance/blueprints?grup=Logistik');
    await expect(page.getByRole('button', { name: 'Logistik' })).toHaveAttribute('aria-pressed', 'true');
    await expect(cards).toHaveCount(7);
    await expect(page.getByTestId('bp-card-PRD-06')).toHaveCount(0);

    await page.getByRole('button', { name: 'Semua' }).click();
    await expect(cards).toHaveCount(56);
    await page.getByTestId('bp-card-PRD-06').click();
    await expect(page).toHaveURL('/finance/blueprints/PRD-06');
    await expect(page.getByRole('heading', { level: 1, name: 'Unggas dan telur' })).toBeVisible();
    await expect(page.getByTestId('bp-code-line')).toHaveText('PRD-06 · 6 tahap · v1.0');
    await expect(page.getByRole('tab', { name: 'Value creation process' })).toHaveAttribute('aria-selected', 'true');
  });

  test('a stage on the cycle map opens its swimlane', async ({ page }) => {
    await open(page);
    await page.goto('/finance/blueprints/PRD-06');
    await expect(page.getByTestId('bp-stage-title')).toBeVisible();
    await page.getByTestId('bp-cycle-E4').click();
    await expect(page).toHaveURL('/finance/blueprints/PRD-06?tab=process&stage=E4');
    await expect(page.getByTestId('bp-cycle-E4')).toHaveAttribute('aria-pressed', 'true');
    await expect(page.getByTestId('bp-stage-title')).toContainText('PR-E4');
    await expect(page.locator('[data-step^="E4."]').first()).toBeVisible();
    await expect(page.locator('[data-step^="E2."]')).toHaveCount(0);
  });

  test('a Plan driver says where it is measured; the link opens Process with the step highlighted', async ({ page }) => {
    await open(page);
    await page.goto('/finance/blueprints/PRD-06?tab=plan&sheet=as');
    await expect(kpis(page)).toHaveCount(6);
    await grid(page).getByRole('button', { name: /^FCR.*, Q1 27E: / }).first().click();
    const link = page.getByTestId('bp-measured-at');
    await expect(link).toHaveText('Diukur di PR-E2.1 · Mencatat sak pakan yang diberikan dan sisanya →');
    await link.click();
    await expect(page).toHaveURL('/finance/blueprints/PRD-06?tab=process&stage=E2&step=E2.1');
    const step = page.locator('[data-step="E2.1"]');
    await expect(step).toHaveAttribute('data-highlighted', 'true');
    await expect(step).toBeInViewport();
    await expect(page.locator('[data-highlighted]')).toHaveCount(1);
  });

  test('a Process driver button opens its cell in the Plan, selected', async ({ page }) => {
    await open(page);
    await page.goto('/finance/blueprints/PRD-06?tab=process&stage=E2');
    await page.getByTestId('bp-feeds').getByRole('button', { name: /^FCR .*→ Business plan$/ }).click();
    await expect(page).toHaveURL(/\/finance\/blueprints\/PRD-06\?tab=plan&sheet=as&cell=C\d+$/);
    const cell = new URL(page.url()).searchParams.get('cell')!;
    await expect(page.getByRole('tab', { name: 'Assumptions' })).toHaveAttribute('aria-selected', 'true');
    await expect(nameBox(page)).toHaveValue(cell);
    await expect(grid(page).locator('[aria-selected="true"] button')).toHaveAccessibleName(/^FCR.*, Q1 27E: /);
  });

  test('a typed edit on a green cell recalculates the KPIs; Reset puts them back', async ({ page }) => {
    await open(page);
    await page.goto('/finance/blueprints/PRD-06?tab=plan&sheet=as');
    await expect(kpis(page)).toHaveText(BASE_KPIS);
    await grid(page).getByRole('button', { name: /^FCR.*, Q1 27E: / }).first().click();
    await page.keyboard.type('2.4');
    await page.keyboard.press('Enter');
    await expect(page.getByTestId('bp-plan-status')).toHaveText('Dihitung ulang.');
    await expect(kpis(page).nth(3)).not.toHaveText(BASE_KPIS[3]);
    await expect(grid(page).getByRole('button', { name: /^FCR.*, Q1 27E: 2\.40?, asumsi, sudah diubah/ })).toBeVisible();
    await page.getByRole('button', { name: 'Reset asumsi' }).click();
    await expect(kpis(page)).toHaveText(BASE_KPIS);
  });

  test('the scenario cell moves the KPIs: 1 Bear, 3 Bull, 2 Base', async ({ page }) => {
    await open(page);
    await page.goto('/finance/blueprints/PRD-06?tab=plan&sheet=as&cell=C6');
    await expect(kpis(page)).toHaveText(BASE_KPIS);
    const scenario = grid(page).getByRole('button', { name: /^Skenario aktif.*, Q1 27E: / });
    const checks = page.getByTestId('bp-checks');
    await expect(checks).toHaveText(/^Checks = 0/);
    const set = async (n: string) => {
      await scenario.click();
      await page.keyboard.type(n);
      await page.keyboard.press('Enter');
      await expect(page.getByTestId('bp-plan-status')).toHaveText('Dihitung ulang.');
      // Moving on clears the message, and the status line shows the checks again: still zero in every case.
      await page.keyboard.press('ArrowRight');
      await expect(checks).toHaveText(/^Checks = 0/);
    };
    await set('1');
    await expect(kpis(page)).toHaveText(['Rp 65.3 miliar', 'Rp 0.8 miliar', '5.0%', 'Rp 16.6 miliar', '2.54×', 'Rp 8.2 miliar']);
    await set('3');
    await expect(kpis(page).first()).toHaveText('Rp 74.4 miliar');
    await expect(kpis(page).nth(1)).toHaveText('Rp 10.7 miliar');
    await set('2');
    await expect(kpis(page)).toHaveText(BASE_KPIS);
  });

  test('the workbook downloads as an .xlsx', async ({ page }) => {
    await open(page);
    await page.goto('/finance/blueprints/PRD-06?tab=plan');
    await expect(kpis(page)).toHaveCount(6);
    const download = page.waitForEvent('download');
    await page.getByRole('button', { name: 'Download .xlsx' }).click();
    const file = await download;
    expect(file.suggestedFilename()).toBe('PRD-06-business-plan.xlsx');
    const fs = await import('node:fs');
    expect(fs.readFileSync((await file.path())!).subarray(0, 2).toString()).toBe('PK');
  });

  test('Kontribusi switches views and reconciles 617.9 to 249.9', async ({ page }) => {
    await open(page);
    await page.goto('/finance/blueprints/PRD-06');
    await page.getByRole('tab', { name: 'Kontribusi' }).click();
    await expect(page).toHaveURL('/finance/blueprints/PRD-06?tab=kontribusi');
    await expect(page.getByTestId('bp-k-produk')).toBeVisible();
    await expect(page.getByTestId('bp-recon')).toContainText('617.9');
    await expect(page.getByTestId('bp-operating-profit')).toContainText('249.9');
    await expect(page.getByTestId('bp-check-banner')).toContainText('Σ per produk = Σ per kandang = Σ matriks = 617.9');
    await page.getByRole('button', { name: 'Per kandang' }).click();
    await expect(page.getByTestId('bp-k-unit')).toBeVisible();
    await expect(page.getByTestId('bp-k-unit').getByRole('row', { name: /^B · closed house blok 2/ })).toContainText('170.1');
    await expect(page.getByTestId('bp-k-unit').getByRole('row', { name: /^Jumlah/ })).toContainText('3,737.6');
    await expect(page.getByTestId('bp-rounding-note')).toHaveText('Angka dibulatkan; jumlah dapat berbeda 0.1 dari penjumlahan baris.');
    await expect(page.getByTestId('bp-waterfall')).toBeVisible();
    await page.getByRole('button', { name: /Matriks/ }).click();
    await expect(page.getByTestId('bp-k-matriks')).toContainText('Kotoran ayam');
  });

  test('/finance/toolkits redirects to /finance/blueprints, replacing the history entry', async ({ page }) => {
    await open(page);
    await page.goto('/');
    await page.goto('/finance/toolkits');
    await expect(page).toHaveURL('/finance/blueprints');
    await expect(page.getByRole('heading', { level: 1, name: 'Industry Blueprints' })).toBeVisible();
    await page.goBack();
    await expect(page).toHaveURL('/');
  });

  test('/admin/toolkits redirects the admin to /admin/blueprints', async ({ page }) => {
    await page.addInitScript(() => {
      const now = Math.floor(Date.now() / 1000);
      const user = { id: '00000000-0000-0000-0000-000000000001', aud: 'authenticated', role: 'authenticated', email: 'tester@example.com', app_metadata: {}, user_metadata: {} };
      localStorage.setItem('sb-127-auth-token', JSON.stringify({ access_token: 'mock-access-token', token_type: 'bearer', expires_in: 3600, expires_at: now + 3600, refresh_token: 'r', user }));
    });
    await open(page);
    await page.route('**/rest/v1/user_roles**', (r) => r.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ role: 'admin' }) }));
    await page.goto('/admin/toolkits');
    await expect(page).toHaveURL('/admin/blueprints');
    await expect(page.getByRole('heading', { level: 1, name: 'Industry Blueprints' })).toBeVisible();
    await expect(page.locator('[data-blueprint-admin="PRD-06"]')).toBeVisible();
  });
});
