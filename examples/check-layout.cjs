// 在已有 Playwright 和 Chromium 的项目里执行。截图保留在独立临时目录。
const {chromium} = require('playwright');
const {mkdtempSync} = require('node:fs');
const {join} = require('node:path');
const {tmpdir} = require('node:os');
const {pathToFileURL} = require('node:url');
const assert = require('node:assert/strict');

async function check(page, mode, prefix) {
  await page.selectOption('#spacing', mode);
  const button = page.getByRole('button', {name:'重新查询'});
  await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
  await page.screenshot({path: prefix + '-' + mode + '.png'});
  const {x, y, covered} = await button.evaluate(b => {
    const r = b.getBoundingClientRect();
    const x = r.x + r.width / 2, y = r.bottom - 2;
    return {x, y, covered: !b.contains(document.elementFromPoint(x, y))};
  });
  await page.mouse.click(x, y);
  const returned = await page.locator('input').evaluate(el =>
    document.activeElement === el && el.value === 'QY001');
  assert.equal(returned, !covered, prefix + ' 底边点击结果不符');
  if (covered) await page.keyboard.press('Escape');
  if (mode === 'ok') {
    assert.equal(covered, false, prefix + ' 修复后下边缘仍不可点');
    await page.keyboard.press('Tab');
    await page.keyboard.press('Tab');
    const visible = await button.evaluate(b => {
      const r = b.getBoundingClientRect();
      const bar = document.querySelector('footer').getBoundingClientRect();
      return document.activeElement === b && r.left >= 0 && r.right <= innerWidth &&
        r.top >= 0 && r.bottom <= Math.min(innerHeight, bar.top);
    });
    assert.ok(visible, prefix + ' 按钮获得键盘焦点后被遮挡');
  }
  return covered;
}

async function run() {
  const root = mkdtempSync(join(tmpdir(), 'layout-'));
  console.log('请人工复核截图，结束后可删除本次目录', root);
  const browser = await chromium.launch();
  try {
    for (const [width, height] of [[390, 844], [1280, 800]]) {
      for (const colorScheme of ['light', 'dark']) {
        const prefix = join(root, width + '-' + colorScheme);
        const page = await browser.newPage({viewport:{width,height}, colorScheme});
        await page.goto(pathToFileURL(join(__dirname, 'layout.html')).href);
        await page.getByLabel('快递单号').fill('QY001');
        await page.getByRole('button', {name:'查询', exact:true}).click();
        await page.getByText(/东区第二综合服务中心/).waitFor();
        const hidden = await check(page, 'bug', prefix);
        assert.equal(hidden, width === 390, '只有窄屏应出现遮挡');
        await check(page, 'ok', prefix);
        console.log(width, colorScheme, '旧版遮挡', hidden, '修复后检查通过');
        await page.close();
      }
    }
  } finally {
    await browser.close();
  }
}

run().catch(error => { console.error(error); process.exitCode = 1; });
