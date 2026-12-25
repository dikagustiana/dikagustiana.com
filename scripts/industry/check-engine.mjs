import assert from 'node:assert/strict';
import { chromium } from 'playwright';
const base = 'http://127.0.0.1:5195/industry/index.html#report/';
const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
  const errors = [];
  page.on('pageerror', (e) => errors.push(e.message));
  page.setDefaultTimeout(12000);
  const cells = () =>
    page
      .locator('#report tbody')
      .first()
      .locator('td')
      .evaluateAll((xs) => xs.map((x) => x.title));
  async function calculate(change) {
    await page.fill('#delta', String(change));
    const result = page.waitForResponse((r) => r.url().endsWith('/calculate'), { timeout: 185000 });
    await page.locator('#sensitivity button[type=submit]').click();
    const response = await result;
    assert.equal(response.status(), 200);
    await page.getByText(/Recalculated ·/).waitFor();
  }
  for (const [id, scenario, change] of [
    ['OPS-38', 'Base', 5],
    ['PRD-06', 'Bear', 0],
    ['grup/0/plan', 'Base', 5],
  ]) {
    await page.goto(base + id);
    await page.locator('#sensitivity').waitFor();
    await page.selectOption('#scenario', scenario);
    const original = await cells();
    assert(original.length > 0);
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 390);
    await calculate(change);
    await page.locator('#impact').waitFor();
    const updated = await cells();
    if (change) assert.notDeepEqual(updated, original);
    else assert.deepEqual(updated, original);
    if (id === 'OPS-38') assert.equal(updated[0], '717921418095.23 Rp');
    if (id.startsWith('grup')) {
      await page.selectOption('#period', 'Monthly');
      await page.selectOption('#company', 'barging');
      await page.getByText(/Recalculated ·/).waitFor();
      await page.selectOption('#company', 'consolidated');
      await page.getByText(/Recalculated ·/).waitFor();
      await page.selectOption('#period', 'Annual');
      assert.deepEqual(await cells(), updated);
    }
    await page.click('#reset-model');
    assert.deepEqual(await cells(), original);
    console.log(id, scenario, change, 'calculation and reset OK');
  }
  assert.deepEqual(errors, []);
} finally {
  await browser.close();
}
