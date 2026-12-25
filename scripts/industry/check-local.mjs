/** Run against the already-running English demo. Does not build or contact a backend. */
import assert from 'node:assert/strict';
import { chromium } from 'playwright';

const base = new URL(process.argv[2] ?? 'http://127.0.0.1:5193');
assert.equal(base.hostname, '127.0.0.1');
assert.equal(base.protocol, 'http:');
const root = new URL('/industry/index.html', base).href;
const browser = await chromium.launch();
const errors = [];
try {
  for (const width of [1440, 1280, 1024, 768, 601, 600, 390, 360]) {
    const page = await browser.newPage({ viewport: { width, height: 900 }, reducedMotion: 'reduce' });
    page.setDefaultTimeout(10000);
    await page.route('**/*', (r) =>
      new URL(r.request().url()).origin === base.origin ? r.continue() : r.abort(),
    );
    page.on('pageerror', (err) => errors.push(err.message));
    const requests = [];
    page.on('request', (r) => requests.push(r.url()));
    await page.goto(base.href);
    await page.locator('header').first().waitFor();
    if (width < 1280) await page.getByLabel('Open navigation menu').click();
    const link = page.locator('a[href="/industry/index.html#industry"]:visible');
    await link.waitFor();
    assert.equal(await link.count(), 1);
    assert.equal(
      requests.some((x) => x.startsWith(base.origin + '/industry/')),
      false,
    );
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
    await link.focus();
    await page.keyboard.press('Enter');
    await page.locator('#opening').waitFor();
    assert.equal(await page.locator('#mast').count(), 1);
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
    if ([601, 600, 390, 1440].includes(width)) {
      await page.goto(root + '#katalog');
      await page.reload();
      const cards = page.locator('#matches a');
      await cards.first().waitFor();
      assert.equal(await cards.count(), 80);
      assert.equal(
        await page.locator('[data-layoutbp].active').getAttribute('data-layoutbp'),
        width <= 600 ? 'list' : 'card',
      );
      await page.fill('#lookup', 'barging');
      await page.locator('a[href="#pt/Barge"]').first().waitFor();
      await page.goto(root + '#esai');
      await page.locator('.essay-index').waitFor();
      assert.equal(await page.locator('.essay-index li em').count(), 49);
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
      await page.goBack();
      await page.waitForSelector('#lookup');
      await page.goForward();
      await page.waitForSelector('.essay-index');
    }
    if (width === 1440 || width === 390) {
      await page.goto(root);
      await page.reload();
      await page.waitForSelector('#bSeg');
      await page.locator('[data-bact=inputs]').first().click();
      const search = page.locator('#asmQ');
      await search.fill('diesel');
      assert.ok((await page.locator('tr.editable').count()) > 0);
      await search.fill('solar');
      assert.ok((await page.locator('tr.editable').count()) > 0);
      for (const company of [
        'Barge',
        'Charter',
        'Mine',
        'Land',
        'Contract',
        'Plant',
        'Steel',
        'Trade',
        'Power',
        'Port',
        'Parent',
      ]) {
        await page.goto(root + '#grup/0/plan');
        await page.reload();
        await page.selectOption('#bEnt', company);
        const values = () =>
          page
            .locator('.bTable tbody td button[data-bcell]')
            .evaluateAll((xs) => xs.map((x) => x.textContent));
        const group = await values();
        assert.ok(group.length > 10);
        await page.goto(root + '#pt/' + company);
        await page.locator('#ptCompany').waitFor();
        await page.locator('[data-ptview="1"]').first().click();
        assert.deepEqual(await values(), group, company + ' changed between routes');
      }
    }
    console.log(width, 'OK');
    await page.close();
  }
  assert.deepEqual(errors, []);
} finally {
  await browser.close();
}
