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
  const covered = await button.evaluate(b => {
    const r = b.getBoundingClientRect();
    // 取按钮底边上方两像素，核实实际接收点击的对象。
    const target = document.elementFromPoint(r.x + r.width / 2, r.bottom - 2);
    return !b.contains(target);
  });
  if (mode === 'ok') {
    assert.equal(covered, false, prefix + ' 修复后下边缘仍不可点');
    await button.click();
    assert.ok(await page.locator('input').evaluate(el =>
      document.activeElement === el && el.value === 'QY001'));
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
        if (width === 390) assert.ok(hidden, '未能重现窄屏遮挡，请检查场景');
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
