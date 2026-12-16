import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright';

const distDir = path.join(process.cwd(), 'docs', '.vitepress', 'dist');
const viewports = [320, 360, 375, 390, 414, 768, 1024, 1280, 1440, 1920];

const mimeTypes = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.mjs': 'application/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.xml': 'application/xml; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8',
  '.woff2': 'font/woff2',
  '.wasm': 'application/wasm',
  '.pf_meta': 'application/octet-stream',
  '.pf_fragment': 'application/octet-stream',
  '.pf_index': 'application/octet-stream',
  '.pagefind': 'application/octet-stream',
};

function startStaticServer() {
  return new Promise((resolve) => {
    const server = http.createServer((req, res) => {
      const urlPath = decodeURIComponent((req.url || '/').split('?')[0]);
      let filePath = path.join(distDir, urlPath);
      if (urlPath.endsWith('/')) {
        filePath = path.join(filePath, 'index.html');
      } else if (fs.existsSync(filePath) && fs.statSync(filePath).isDirectory()) {
        filePath = path.join(filePath, 'index.html');
      }
      if (!fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
        const notFound = path.join(distDir, '404.html');
        res.writeHead(404, { 'Content-Type': 'text/html; charset=utf-8' });
        res.end(fs.readFileSync(notFound));
        return;
      }
      const ext = path.extname(filePath).toLowerCase();
      res.writeHead(200, { 'Content-Type': mimeTypes[ext] || 'application/octet-stream' });
      fs.createReadStream(filePath).pipe(res);
    });
    server.listen(0, '127.0.0.1', () => {
      const addr = server.address();
      resolve({ server, port: addr.port });
    });
  });
}

async function run() {
  if (!fs.existsSync(distDir)) {
    throw new Error('dist directory missing; run npm run build first');
  }
  const { server, port } = await startStaticServer();
  const baseUrl = `http://127.0.0.1:${port}`;
  const chromePath = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
  const browser = await chromium.launch({
    headless: true,
    ...(fs.existsSync(chromePath) ? { executablePath: chromePath } : {}),
  });

  const report = {
    baseUrl,
    viewportsTested: [],
    overflowFailures: [],
    consoleErrors: [],
    pageErrors: [],
    functionalChecks: {},
  };

  try {
    const context = await browser.newContext({
      viewport: { width: 1280, height: 800 },
      permissions: ['clipboard-write'],
    });
    const page = await context.newPage();
    let ignore404Console = false;

    page.on('console', (msg) => {
      if (msg.type() === 'error') {
        if (ignore404Console && msg.text().includes('404')) return;
        report.consoleErrors.push(msg.text());
      }
    });
    page.on('pageerror', (err) => {
      report.pageErrors.push(err.message);
    });

    // 1. Check all 10 viewports on Home + Guangsuyun + Tools
    for (const width of viewports) {
      await page.setViewportSize({ width, height: 800 });
      for (const route of ['/', '/brands/guangsuyun/', '/tools/plan-filter/']) {
        await page.goto(`${baseUrl}${route}`, { waitUntil: 'networkidle' });
        const overflow = await page.evaluate(() => {
          return document.documentElement.scrollWidth > window.innerWidth;
        });
        if (overflow) {
          report.overflowFailures.push({ width, route });
        }
      }
      report.viewportsTested.push(width);
    }

    // 2. Desktop functional checks (1280px)
    await page.setViewportSize({ width: 1280, height: 800 });
    await page.goto(`${baseUrl}/`, { waitUntil: 'networkidle' });

    // Test Pagefind search modal with Chinese & English query
    await page.click('.wb-search-btn');
    await page.fill('#pf-search-input', '光速云');
    await page.waitForTimeout(700);
    const zhHits = await page.locator('.pf-hit').count();
    await page.fill('#pf-search-input', 'Clash Verge Rev');
    await page.waitForTimeout(700);
    const enHits = await page.locator('.pf-hit').count();
    report.functionalChecks.pagefindSearch = { zhHits, enHits };
    await page.keyboard.press('Escape');

    // Test Client Selector tool
    await page.goto(`${baseUrl}/tools/client-selector/`, { waitUntil: 'networkidle' });
    await page.selectOption('#cs-platform', 'ios');
    const iosCount = await page.locator('.cs-item').count();
    report.functionalChecks.clientSelectorIosCount = iosCount;

    // Test Compatibility Lookup
    await page.goto(`${baseUrl}/tools/compatibility/`, { waitUntil: 'networkidle' });
    await page.selectOption('#sc-brand', 'kuaili');
    const kuailiNote = await page.locator('.sc-detail').textContent();
    report.functionalChecks.compatibilityKuaili = kuailiNote?.includes('一次性') || false;

    // Test Guangsuyun page images & affiliate CTA
    await page.goto(`${baseUrl}/brands/guangsuyun/`, { waitUntil: 'networkidle' });
    const imgLocators = page.locator('.ev-img-box img');
    const imgTotal = await imgLocators.count();
    for (let i = 0; i < imgTotal; i++) {
      await imgLocators.nth(i).scrollIntoViewIfNeeded();
    }
    await page.waitForTimeout(800);
    const gsyImagesOk = await page.evaluate(() => {
      const imgs = Array.from(document.querySelectorAll('.ev-img-box img'));
      return { total: imgs.length, loaded: imgs.filter((i) => i.complete && i.naturalWidth > 0).length };
    });
    const gsyAff = await page.locator('a[href="https://sahude.gsyvipaff.com/#/?code=keqgvT5Y"]').first().getAttribute('rel');
    const gsyTocCount = await page.locator('.wb-toc-list a').count();
    const gsyPagerCount = await page.locator('.wb-pager a').count();
    const gsyH1BeforeAns = await page.evaluate(() => {
      const h1 = document.querySelector('.vp-doc h1');
      const ans = document.querySelector('.wb-answer-box');
      return Boolean(h1 && ans && h1.getBoundingClientRect().top < ans.getBoundingClientRect().top);
    });
    const ogImg = await page.locator('meta[property="og:image"]').getAttribute('content');
    report.functionalChecks.guangsuyunImages = gsyImagesOk;
    report.functionalChecks.guangsuyunAffiliateRel = gsyAff;
    report.functionalChecks.guangsuyunTocLinks = gsyTocCount;
    report.functionalChecks.guangsuyunPagerLinks = gsyPagerCount;
    report.functionalChecks.h1BeforeAnswerBox = gsyH1BeforeAns;
    report.functionalChecks.ogImage = ogImg;

    // Test code block copy button on client guide
    await page.goto(`${baseUrl}/clients/clash-verge-rev/`, { waitUntil: 'networkidle' });
    const copyBtn = page.locator('.wb-copy-btn').first();
    const copyBtnCount = await page.locator('.wb-copy-btn').count();
    await copyBtn.click();
    await page
      .waitForFunction(() => document.querySelector('.wb-copy-btn')?.textContent?.trim() !== '复制', { timeout: 2500 })
      .catch(() => {});
    const copiedText = await copyBtn.textContent();
    report.functionalChecks.codeCopyButton = { count: copyBtnCount, afterClick: copiedText?.trim() };

    // Test Short Drama Cost Calculator
    await page.goto(`${baseUrl}/tools/short-drama-cost/`, { waitUntil: 'networkidle' });
    const sdBudgetText = await page.locator('.sd-stat-main strong').textContent();
    report.functionalChecks.shortDramaCalculator = sdBudgetText;

    // Test Mobile menu toggle at 375px
    await page.setViewportSize({ width: 375, height: 812 });
    await page.goto(`${baseUrl}/`, { waitUntil: 'networkidle' });
    await page.click('.wb-mobile-toggle');
    const drawerVisible = await page.locator('.wb-mobile-drawer').isVisible();
    report.functionalChecks.mobileDrawer = drawerVisible;

    // Test 404 route
    ignore404Console = true;
    const res404 = await page.goto(`${baseUrl}/non-existent-page-check/`, { waitUntil: 'networkidle' });
    const robots404 = await page.locator('meta[name="robots"]').getAttribute('content');
    const h1Count404 = await page.locator('h1').count();
    const h1Text404 = (await page.locator('h1').first().textContent())?.trim() || '';
    report.functionalChecks.page404 = { status: res404?.status(), robots: robots404, h1Count: h1Count404, h1Text: h1Text404 };

    await context.close();
  } finally {
    await browser.close();
    server.close();
  }

  console.log(JSON.stringify(report, null, 2));

  if (
    report.overflowFailures.length > 0 ||
    report.consoleErrors.length > 0 ||
    report.pageErrors.length > 0 ||
    report.functionalChecks.pagefindSearch.zhHits < 1 ||
    report.functionalChecks.pagefindSearch.enHits < 1 ||
    report.functionalChecks.guangsuyunImages.loaded < 6 ||
    report.functionalChecks.guangsuyunTocLinks < 5 ||
    report.functionalChecks.guangsuyunPagerLinks < 1 ||
    !report.functionalChecks.h1BeforeAnswerBox ||
    report.functionalChecks.codeCopyButton.count < 1 ||
    report.functionalChecks.codeCopyButton.afterClick !== '已复制' ||
    !report.functionalChecks.mobileDrawer ||
    report.functionalChecks.page404.status !== 404 ||
    report.functionalChecks.page404.h1Count !== 1
  ) {
    process.exit(1);
  }
}

run();
