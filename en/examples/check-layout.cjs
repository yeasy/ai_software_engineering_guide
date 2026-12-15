// Run with Playwright and Chromium installed. Screenshots go in a temporary directory.
const {chromium} = require('playwright');
const {mkdtempSync} = require('node:fs');
const {join} = require('node:path');
const {tmpdir} = require('node:os');
const {pathToFileURL} = require('node:url');
const assert = require('node:assert/strict');

async function check(page, mode, prefix) {
  await page.selectOption('#spacing', mode);
  const button = page.getByRole('button', {name:'Track again'});
  await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
  await page.screenshot({path: prefix + '-' + mode + '.png'});
  const covered = await button.evaluate(b => {
    const r = b.getBoundingClientRect();
    // Check which element receives a click two pixels above the bottom edge.
    const target = document.elementFromPoint(r.x + r.width / 2, r.bottom - 2);
    return !b.contains(target);
  });
  if (mode === 'ok') {
    assert.equal(covered, false, prefix + ' The lower edge is still obscured after the fix.');
    await button.click();
    assert.ok(await page.locator('input').evaluate(el =>
      document.activeElement === el && el.value === 'QY001'));
  }
  return covered;
}

async function run() {
  const root = mkdtempSync(join(tmpdir(), 'layout-'));
  console.log('Review the screenshots, then delete this directory', root);
  const browser = await chromium.launch();
  try {
    for (const [width, height] of [[390, 844], [1280, 800]]) {
      for (const colorScheme of ['light', 'dark']) {
        const prefix = join(root, width + '-' + colorScheme);
        const page = await browser.newPage({viewport:{width,height}, colorScheme});
        await page.goto(pathToFileURL(join(__dirname, 'layout.html')).href);
        await page.getByLabel('Tracking number').fill('QY001');
        await page.getByRole('button', {name:'Track', exact:true}).click();
        await page.getByText(/East District Service Center No\. 2/).waitFor();
        const hidden = await check(page, 'bug', prefix);
        assert.equal(hidden, width === 390, 'Only the narrow viewport should show an overlap.');
        await check(page, 'ok', prefix);
        console.log(width, colorScheme, 'Overlap before fix', hidden, 'Checks passed after fix');
        await page.close();
      }
    }
  } finally {
    await browser.close();
  }
}

run().catch(error => { console.error(error); process.exitCode = 1; });
