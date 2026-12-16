import fs from 'node:fs';
import path from 'node:path';

const root = process.cwd();
const docsDir = path.join(root, 'docs');
const distDir = path.join(root, 'docs', '.vitepress', 'dist');
const reportsDir = path.join(root, 'reports');
const validationOut = path.join(reportsDir, 'prelaunch-seo-validation.json');

const SITE_URL = 'https://clashverger.homes';
const INDEXABLE = process.env.INDEXABLE !== 'false';

function walk(dir, ext, skipDirs = new Set(['_pagefind', 'assets', '.vitepress'])) {
  const out = [];
  if (!fs.existsSync(dir)) return out;
  for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, ent.name);
    if (ent.isDirectory()) {
      if (skipDirs.has(ent.name)) continue;
      out.push(...walk(full, ext, skipDirs));
    } else if (ent.isFile() && ent.name.endsWith(ext)) {
      out.push(full);
    }
  }
  return out.sort();
}

function toUrlPath(htmlFile) {
  const rel = path.relative(distDir, htmlFile).replace(/\\/g, '/');
  if (rel === 'index.html') return '/';
  if (rel === '404.html') return '/404.html';
  return '/' + rel.replace(/(^|\/)index\.html$/, '$1');
}

function decodeHtml(s) {
  return s
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'");
}

function stripTags(html) {
  return html
    .replace(/<script[\s\S]*?<\/script>/gi, ' ')
    .replace(/<style[\s\S]*?<\/style>/gi, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

function countHan(s) {
  return (s.match(/[\u4e00-\u9fff]/g) || []).length;
}

if (!fs.existsSync(distDir)) {
  console.error('[prelaunch-seo] dist directory missing. Run npm run build first.');
  process.exit(1);
}

const htmlFiles = walk(distDir, '.html');
const validRoutes = new Set(htmlFiles.map(toUrlPath));

// Parse sitemap.xml
const sitemapPath = path.join(distDir, 'sitemap.xml');
const sitemapRaw = fs.existsSync(sitemapPath) ? fs.readFileSync(sitemapPath, 'utf-8') : '';
const sitemapUrls = new Map();
for (const m of sitemapRaw.matchAll(/<url>([\s\S]*?)<\/url>/g)) {
  const loc = m[1].match(/<loc>([^<]+)<\/loc>/)?.[1]?.trim();
  const lastmod = m[1].match(/<lastmod>([^<]+)<\/lastmod>/)?.[1]?.trim() || '';
  if (loc) sitemapUrls.set(loc, lastmod);
}

const robotsRaw = fs.existsSync(path.join(distDir, 'robots.txt'))
  ? fs.readFileSync(path.join(distDir, 'robots.txt'), 'utf-8')
  : '';
const headersRaw = fs.existsSync(path.join(distDir, '_headers'))
  ? fs.readFileSync(path.join(distDir, '_headers'), 'utf-8')
  : '';
const hasHtaccess = fs.existsSync(path.join(distDir, '.htaccess'));
const hasPagefind = fs.existsSync(path.join(distDir, '_pagefind', 'pagefind.js'));

const adjacency = new Map();
const perUrl = [];
const blockers = [];

for (const file of htmlFiles) {
  const urlPath = toUrlPath(file);
  const html = fs.readFileSync(file, 'utf-8');
  const fullCanonical = `${SITE_URL}${urlPath}`;

  const titles = [...html.matchAll(/<title>([\s\S]*?)<\/title>/gi)].map((m) => decodeHtml(m[1].trim()));
  const descMatch = html.match(/<meta\s+name=["']description["']\s+content=["']([\s\S]*?)["']/i);
  const desc = descMatch ? decodeHtml(descMatch[1].trim()) : '';
  const robotsMatches = [...html.matchAll(/<meta\s+name=["']robots["']\s+content=["']([^"']*)["']/gi)].map((m) =>
    m[1].trim()
  );
  const canonicals = [...html.matchAll(/<link\s+rel=["']canonical["']\s+href=["']([^"']*)["']/gi)].map((m) => m[1]);
  const ogTitle = html.match(/<meta\s+property=["']og:title["']\s+content=["']([^"']*)["']/i)?.[1] || '';
  const ogUrl = html.match(/<meta\s+property=["']og:url["']\s+content=["']([^"']*)["']/i)?.[1] || '';
  const ogImg = html.match(/<meta\s+property=["']og:image["']\s+content=["']([^"']*)["']/i)?.[1] || '';
  const lang = html.match(/<html\b[^>]*\blang=["']([^"']*)["']/i)?.[1] || '';
  const viewport = html.match(/<meta\s+name=["']viewport["']\s+content=["']([^"']*)["']/i)?.[1] || '';

  const h1Count = (html.match(/<h1[\s>]/gi) || []).length;
  const mainHtml = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/i)?.[1] || '';
  const bodyHan = countHan(stripTags(mainHtml));

  // JSON-LD schema types
  const schemaTypes = [];
  let schemaValid = true;
  for (const ldm of html.matchAll(/<script\s+type=["']application\/ld\+json["']>([\s\S]*?)<\/script>/gi)) {
    try {
      const parsed = JSON.parse(ldm[1]);
      const graph = parsed['@graph'] || [parsed];
      for (const n of graph) {
        if (n['@type']) schemaTypes.push(n['@type']);
        if (['AggregateRating', 'Review'].includes(n['@type']) || n.aggregateRating) {
          schemaValid = false;
        }
      }
    } catch {
      schemaValid = false;
    }
  }

  // Extract internal outgoing routes from anchors
  const outs = new Set();
  for (const hrefM of html.matchAll(/\bhref="(\/[^"#?]*)(?:[#?][^"]*)?"/gi)) {
    const raw = hrefM[1];
    const norm = raw === '/' || raw === '/404.html' ? raw : raw.endsWith('/') ? raw : `${raw}/`;
    if (validRoutes.has(norm) && norm !== urlPath) {
      outs.add(norm);
    }
  }
  adjacency.set(urlPath, outs);

  const isNonIndexableRoute = urlPath === '/404.html' || urlPath === '/search/';
  const expectIndexed = INDEXABLE && !isNonIndexableRoute;
  const urlIssues = [];

  if (titles.length !== 1 || !titles[0]) urlIssues.push('INVALID_TITLE_COUNT');
  if (!desc) urlIssues.push('MISSING_DESCRIPTION');
  if (lang !== 'zh-CN') urlIssues.push('LANG_NOT_ZH_CN');
  if (!viewport.includes('width=device-width')) urlIssues.push('MISSING_VIEWPORT');
  if (robotsMatches.length !== 1) urlIssues.push('DUPLICATE_OR_MISSING_ROBOTS_META');

  if (expectIndexed) {
    if (!robotsMatches[0]?.includes('index')) urlIssues.push('EXPECTED_INDEXABLE_ROBOTS');
    if (canonicals.length !== 1 || canonicals[0] !== fullCanonical) urlIssues.push('CANONICAL_MISMATCH');
    if (!sitemapUrls.has(fullCanonical)) urlIssues.push('MISSING_FROM_SITEMAP');
    if (!ogTitle || ogUrl !== fullCanonical || !ogImg.endsWith('/og-cover.png')) urlIssues.push('OG_INCOMPLETE');
    if (!schemaValid || schemaTypes.length === 0) urlIssues.push('SCHEMA_INVALID');
    if (h1Count !== 1) urlIssues.push('H1_COUNT_NOT_1');
  } else {
    if (!robotsMatches[0]?.includes('noindex')) urlIssues.push('EXPECTED_NOINDEX');
    if (sitemapUrls.has(fullCanonical)) urlIssues.push('NOINDEX_IN_SITEMAP');
    if (urlPath !== '/404.html' && h1Count !== 1) urlIssues.push('H1_COUNT_NOT_1');
  }

  if (urlIssues.length > 0) {
    blockers.push({ url: urlPath, issues: urlIssues });
  }

  perUrl.push({
    url: urlPath,
    canonical: canonicals[0] || null,
    title: titles[0] || '',
    robots: robotsMatches[0] || '',
    inSitemap: sitemapUrls.has(fullCanonical),
    expectIndexed,
    h1Count,
    bodyHan,
    schemaTypes,
    outgoingRoutes: outs.size,
    clickDepth: null,
    status: urlIssues.length === 0 ? 'PASS' : 'FAIL',
    issues: urlIssues,
  });
}

// Compute BFS click-depth from "/"
const depthMap = new Map([['/', 0]]);
const queue = ['/'];
while (queue.length > 0) {
  const cur = queue.shift();
  const d = depthMap.get(cur);
  for (const nxt of adjacency.get(cur) || []) {
    if (!depthMap.has(nxt)) {
      depthMap.set(nxt, d + 1);
      queue.push(nxt);
    }
  }
}

const orphanUrls = [];
let maxClickDepth = 0;
for (const entry of perUrl) {
  const d = depthMap.get(entry.url);
  entry.clickDepth = d ?? null;
  if (d !== undefined && d > maxClickDepth) maxClickDepth = d;
  if (entry.url !== '/404.html' && d === undefined) {
    orphanUrls.push(entry.url);
  }
}

// Infrastructure environment checks
const infraIssues = [];
if (INDEXABLE) {
  if (!robotsRaw.includes('Allow: /') || !robotsRaw.includes(`Sitemap: ${SITE_URL}/sitemap.xml`)) {
    infraIssues.push('ROBOTS_PROD_MISMATCH');
  }
  if (/X-Robots-Tag:\s*noindex/i.test(headersRaw)) {
    infraIssues.push('PROD_HEADERS_CONTAINS_NOINDEX');
  }
  if (sitemapUrls.size !== perUrl.filter((x) => x.expectIndexed).length) {
    infraIssues.push('SITEMAP_INDEXABLE_COUNT_MISMATCH');
  }
} else {
  if (!robotsRaw.includes('Disallow: /')) {
    infraIssues.push('STAGING_ROBOTS_MISSING_DISALLOW');
  }
  if (!/X-Robots-Tag:\s*noindex/i.test(headersRaw)) {
    infraIssues.push('STAGING_HEADERS_MISSING_X_ROBOTS_NOINDEX');
  }
  if (sitemapUrls.size !== 0) {
    infraIssues.push('STAGING_SITEMAP_NOT_EMPTY');
  }
}
if (!hasHtaccess) infraIssues.push('DIST_HTACCESS_MISSING');
if (!hasPagefind) infraIssues.push('PAGEFIND_INDEX_MISSING');

const report = {
  generatedAt: '2026-12-16',
  domain: SITE_URL,
  indexable: INDEXABLE,
  environmentLabel: INDEXABLE ? 'local_production_candidate' : 'local_staging_noindex_build',
  summary: {
    totalHtmlPages: perUrl.length,
    indexablePages: perUrl.filter((x) => x.expectIndexed).length,
    noindexPages: perUrl.filter((x) => !x.expectIndexed).length,
    sitemapUrls: sitemapUrls.size,
    urlPassCount: perUrl.filter((x) => x.status === 'PASS').length,
    urlFailCount: perUrl.filter((x) => x.status === 'FAIL').length,
    orphanUrlCount: orphanUrls.length,
    maxClickDepth,
    hasDistHtaccess: hasHtaccess,
    hasPagefindIndex: hasPagefind,
    infraIssueCount: infraIssues.length,
    infraIssues,
  },
  quadChecks: {
    A_contentDepthAndIntegrity: perUrl.every((x) => x.url === '/404.html' || x.bodyHan > 0) ? 'PASS' : 'FAIL',
    B_technicalSeoGeoAeo: blockers.length === 0 ? 'PASS' : 'FAIL',
    C_internalLinksAndUxDepth: orphanUrls.length === 0 && maxClickDepth <= 3 ? 'PASS' : 'WARN',
    D_deploymentAndPlatformReadiness: infraIssues.length === 0 ? 'PASS' : 'FAIL',
    externalProductionAndWebmaster: 'NOT_RUN (awaiting deployment authorization & Search Console credentials)',
  },
  orphanUrls,
  blockers,
  urls: perUrl,
};

if (INDEXABLE || !fs.existsSync(validationOut)) {
  fs.mkdirSync(reportsDir, { recursive: true });
  fs.writeFileSync(validationOut, JSON.stringify(report, null, 2) + '\n', 'utf-8');
}

console.log(JSON.stringify(report.summary, null, 2));
console.log('quadChecks:', JSON.stringify(report.quadChecks, null, 2));

if (blockers.length > 0 || orphanUrls.length > 0 || infraIssues.length > 0) {
  console.error('[prelaunch-seo] Failed checks:', { blockers: blockers.slice(0, 10), orphanUrls, infraIssues });
  process.exit(1);
}
