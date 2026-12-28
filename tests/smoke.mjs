// 上線後複查 smoke test：開正式站、查標題/關鍵元素/console 錯誤/手機溢出
// 用法: node tests/smoke.mjs [url]
import { chromium } from 'playwright';

const URL_ = process.argv[2] || 'https://ai-empire-projects.vivkersatin.workers.dev/';
const TITLE = 'AI 帝國';
const SELECTORS = ["a[href*=\"/projects/\"]"];
const CLICK = null; // {selector, expectAfter} 或 null

const fail = [];
const proxy = process.env.HTTPS_PROXY || process.env.https_proxy;
const browser = await chromium.launch(proxy ? { proxy: { server: proxy, bypass: 'localhost,127.0.0.1' } } : {});
for (const vp of [{name:'desktop',width:1280,height:800},{name:'mobile',width:390,height:844}]) {
  const page = await browser.newPage({ viewport: vp });
  const errors = [];
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  page.on('pageerror', e => errors.push(String(e)));
  const resp = await page.goto(URL_, { waitUntil: 'domcontentloaded', timeout: 30000 });
  if (!resp || resp.status() >= 400) fail.push(`${vp.name}: HTTP ${resp && resp.status()}`);
  await page.waitForTimeout(4000);
  const title = await page.title();
  if (!title.includes(TITLE)) fail.push(`${vp.name}: title="${title}" 不含 ${TITLE}`);
  for (const sel of SELECTORS) {
    if (!(await page.locator(sel).count())) fail.push(`${vp.name}: 缺元素 ${sel}`);
  }
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  if (overflow > 2) fail.push(`${vp.name}: 橫向溢出 ${overflow}px`);
  const serious = errors.filter(e => !/favicon|404|Failed to load resource/.test(e));
  if (serious.length) fail.push(`${vp.name}: console 錯誤 ${serious.slice(0,3).join(' | ')}`);
  if (CLICK && vp.name === 'desktop') {
    const el = page.locator(CLICK.selector).first();
    if (await el.count()) {
      await el.click().catch(() => {});
      await page.waitForTimeout(800);
      if (!(await page.locator(CLICK.expectAfter).count())) fail.push(`click ${CLICK.selector} 後缺 ${CLICK.expectAfter}`);
    }
  }
  await page.close();
}
await browser.close();
if (fail.length) { console.error('SMOKE FAIL\n' + fail.join('\n')); process.exit(1); }
console.log('SMOKE OK', URL_);
