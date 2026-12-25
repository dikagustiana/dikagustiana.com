import assert from 'node:assert/strict';
import { chromium } from 'playwright';

const browser = await chromium.launch();
const origin = process.argv[2] ?? 'http://127.0.0.1:5195';
assert.match(origin, /^http:\/\/127\.0\.0\.1:\d+$/);
const base = origin + '/industry/index.html';
try {
  for (const width of [1440, 390]) {
    const page = await browser.newPage({ viewport: { width, height: 880 } });
    const errors = [],
      requests = [];
    page.setDefaultTimeout(5500);
    page.on('pageerror', (e) => errors.push(e.message));
    page.on('request', (r) => {
      if (r.url().endsWith('.json')) requests.push(r.url());
    });
    await page.route('**/*', (r) =>
      r
        .request()
        .url()
        .startsWith(origin + '/')
        ? r.continue()
        : r.abort(),
    );
    await page.goto(new URL('/', base).href);
    if (width === 390) await page.getByLabel('Open navigation menu').click();
    await page.locator('a[href="/industry/index.html#industry"]:visible').click();
    await page.locator('#opening').waitFor();
    await page.goto(new URL(width === 390 ? '/industry/' : '/industry', base).href);
    await page.locator('#opening').waitFor();
    assert.equal(page.url(), base + '#industry');
    requests.length = 0;
    await page.goto(base + '#katalog');
    await page.locator('#matches a').first().waitFor();
    const links = page.locator('#matches a');
    const targets = {
      'PRD-06': 'kasus',
      'PRD-16': 'pt/Plant',
      'OPS-35': 'pt/Trade',
      'OPS-37': 'pt/Land',
      'OPS-38': 'pt/Barge',
      'OPS-43': 'pt/Port',
      'OPS-44': 'pt/Contract',
      'PRD-45': 'pt/Mine',
      'OPS-64': 'pt/Parent',
      'PRD-77': 'pt/Power',
    };
    const cards = await links.evaluateAll((items) =>
      items.map((a) => ({
        code: a.querySelector('small').textContent.trim(),
        hash: a.hash,
        labels: [...a.querySelectorAll('.cSt span')].map((el) => el.textContent.trim()),
      })),
    );
    assert.equal(new Set(cards.map((c) => c.code)).size, 80);
    for (const { code, hash, labels } of cards) {
      assert.equal(hash, '#' + (targets[code] ?? 'paket/' + Number(code.slice(4))), code);
      assert.deepEqual(labels, ['Process', 'Business plan', 'Contribution']);
    }
    assert.equal(requests.length, 0);
    await page.locator('#matches a[href="#paket/1"]').click();
    await page.locator('.leadD h1').waitFor();
    assert((await page.locator('.pairD .readD').count()) > 0);
    await page.locator('.pairD a[href="#report/PRD-01"]').waitFor();
    await page.goBack();
    await page.locator('#matches a[href="#kasus"]').click();
    await page.locator('#industry-finance nav a[href="#report/PRD-06"]').waitFor();
    await page.goBack();
    await page.locator('#matches a[href="#pt/Barge"]').click();
    await page.locator('#ptCompany').waitFor();
    assert.equal(requests.length, 0);
    await page.locator('#industry-finance nav a[href="#report/OPS-38"]').click();
    const report = page.locator('#report');
    await report.locator('table').first().waitFor();
    assert.equal(requests.length, 1);
    await report.locator('a[href="#report/pt/Barge"]').click();
    await page.locator('#company').waitFor();
    assert.equal(await page.inputValue('#company'), 'barging');
    await page.selectOption('#period', 'Monthly');
    await page.selectOption('#year', '2035');
    assert.equal(await report.locator('thead').first().locator('th').count(), 13);
    const download = page.waitForEvent('download');
    await page.click('#export-report');
    const stream = await (await download).createReadStream();
    let csv = '';
    for await (const chunk of stream) csv += chunk;
    assert(csv.includes('2035-12') && !csv.includes('2034-12') && csv.includes('Rp million'));
    await page.locator('#industry-finance nav a[href="#pt/Barge"]').click();
    await page.locator('#ptCompany').waitFor();
    assert.equal(await report.locator('table').count(), 0);
    await page.locator('#industry-finance nav a[href="#report/pt/Barge"]').click();
    await page.locator('#company').waitFor();
    await page.selectOption('#package', 'E SK-80');
    await page.waitForURL(base + '#report/nickel/E/SK-80/consolidated');
    await page.locator('#company').waitFor();
    await page.selectOption('#scenario', 'Bear');
    assert.equal(await page.inputValue('#package'), 'E SK-80');
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width);
    await page.goto(base + '#report/PRD-06');
    await page.locator('#industry-finance nav a[href="#kasus"]').click();
    await page.locator('#industry-finance nav a[href="#report/PRD-06"]').click();
    await report.locator('table').first().waitFor();
    await page.goto(base + '#report/PRD-01');
    await page.locator('#industry-finance nav a[href="#paket/1"]').click();
    await page.goBack();
    await report.locator('table').first().waitFor();
    if (width === 1440) {
      for (const { code, hash: destination } of cards) {
        const hash = '#report/' + code;
        if (destination.startsWith('#paket/')) {
          await page.goto(base + destination);
          await page.locator('.pairD a[href="' + hash + '"]').waitFor();
        }
        await page.goto(base + hash);
        await report
          .locator('small')
          .filter({ hasText: hash.slice(8) })
          .waitFor();
        assert.equal(await report.locator('tbody').first().locator('td').count(), 54);
      }
    }
    await page.route('**/*.json', (r) => r.abort());
    await page.goto(base + '#report/pt/Steel');
    await report.getByText('Data unavailable').waitFor();
    assert.equal(await report.locator('table').count(), 0);
    await page.goto(base + '#esai');
    await page.locator('.essay-index').waitFor();
    assert.equal(await page.locator('.essay-index li').count(), 49);
    assert.deepEqual(errors, []);
    console.log(width, 'integrated checks passed');
    await page.close();
  }
} finally {
  await browser.close();
}
