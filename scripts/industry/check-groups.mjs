/** Compare displayed group values against the independently verified local DI-Lab release. */
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright';
const manifest = process.env.INDUSTRY_NICKEL_MANIFEST;
assert(manifest, 'Set INDUSTRY_NICKEL_MANIFEST before running the group checks.');
const release = JSON.parse(readFileSync(manifest, 'utf8'));
const url = 'http://127.0.0.1:5194/industry-data/index.html';
const browser = await chromium.launch();
try {
  const p = await browser.newPage({ viewport: { width: 390, height: 844 } });
  p.setDefaultTimeout(10000);
  const errors = [];
  p.on('pageerror', (e) => errors.push(e.message));
  await p.goto(url + '#grup/0/plan');
  await p.waitForSelector('#package');
  const groups = {
    'nickel-downstream': 'B',
    'nickel-to-mhp': 'E',
    'nickel-to-stainless': 'D',
    'nickel-integrated': 'F',
  };
  let count = 0;
  for (const item of release.entries) {
    const src = JSON.parse(
      readFileSync(path.join(path.dirname(manifest), 'keluaran', item.file), 'utf8'),
    );
    const name = groups[item.group_id] + ' ' + item.structure;
    await p.selectOption('#package', name);
    await p.waitForFunction(
      (name) => document.querySelector('small')?.textContent.startsWith(name),
      name,
    );
    assert((await p.locator('#report').innerText()).includes(src.status));
    assert.equal(await p.locator('details li').count(), src.caveats?.length ?? 0);
    assert.equal(await p.evaluate(() => document.documentElement.scrollWidth), 390);
    for (const sc of src.scenarios) {
      await p.selectOption('#scenario', sc.name);
      for (const grain of ['Annual', 'Quarterly', 'Monthly']) {
        await p.selectOption('#period', grain);
        const expected = ['income_statement', 'balance_sheet', 'cash_flow', 'equity'].flatMap((key) =>
          sc.consolidated[key].flatMap((r) =>
            grain === 'Annual' ? Object.values(r.values) : r[grain.toLowerCase()],
          ),
        );
        const raw = await p
          .locator('tbody td')
          .evaluateAll((t) => t.map((c) => c.title.replace(' Rp million', '') || null));
        assert.equal(raw.length, expected.length);
        assert.equal(
          raw.findIndex((x, i) => x !== expected[i]),
          -1,
          name + ' ' + grain,
        );
        count += raw.length;
      }
    }
    console.log(name, src.status, count);
  }
  await p.goto(url + '#pt/Barge');
  await p.waitForFunction(() => document.querySelector('#company')?.value === 'barging');
  assert.equal(await p.inputValue('#package'), 'F SK-100');
  await p.selectOption('#company', 'electricity');
  await p.waitForFunction(() => document.querySelector('h1')?.innerText.includes('electricity'));
  await p.goto(url + '#pt/HPAL');
  await p.waitForFunction(() => document.querySelector('#company')?.value === 'hpal');
  assert.equal(await p.inputValue('#package'), 'E SK-100');
  await p.goto(url + '#pt/Charter');
  await p.getByText('Model unavailable').waitFor();
  assert.deepEqual(errors, []);
  console.log('PASS', count, 'source values');
} finally {
  await browser.close();
}
