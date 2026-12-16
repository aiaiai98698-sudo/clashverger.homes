import fs from 'node:fs';
import path from 'node:path';

const SITE_HOST = 'clashverger.homes';
const SITE_ORIGIN = `https://${SITE_HOST}`;
const ENDPOINT = 'https://api.indexnow.org/indexnow';
const MAX_URLS_PER_BATCH = 10000;

const args = process.argv.slice(2);
const isSubmit = args.includes('--submit');
const isAll = args.includes('--all');
const urlsFileArg = args.find((a) => a.startsWith('--urls-file='))?.split('=')[1];
const indexable = process.env.INDEXABLE !== 'false';

const root = process.cwd();
const distDir = path.join(root, 'docs', '.vitepress', 'dist');
const sitemapPath = path.join(distDir, 'sitemap.xml');
const statePath = path.join(root, 'reports', 'indexnow-state.json');
const logPath = path.join(root, 'reports', 'indexnow-last-run.json');

if (!fs.existsSync(sitemapPath)) {
  console.error('[indexnow] sitemap.xml not found. Run npm run build first.');
  process.exit(1);
}

// Parse <loc> and <lastmod> from generated sitemap.xml
const xml = fs.readFileSync(sitemapPath, 'utf-8');
const sitemapEntries = [];
for (const m of xml.matchAll(/<url>([\s\S]*?)<\/url>/g)) {
  const loc = m[1].match(/<loc>([^<]+)<\/loc>/)?.[1]?.trim();
  const lastmod = m[1].match(/<lastmod>([^<]+)<\/lastmod>/)?.[1]?.trim() || '';
  if (loc) sitemapEntries.push({ loc, lastmod });
}

// Ownership & deduplication filter
function normalizeOwnedUrls(rawList) {
  const seen = new Set();
  const valid = [];
  for (const raw of rawList) {
    const u = String(raw || '').trim();
    if (!u.startsWith(`${SITE_ORIGIN}/`) && u !== SITE_ORIGIN) continue;
    if (u.endsWith('/404.html') || u.includes('/search/')) continue;
    if (seen.has(u)) continue;
    seen.add(u);
    valid.push(u);
  }
  return valid;
}

// Compute incremental diff queue against last submitted state unless --all or --urls-file is provided
const prevState = fs.existsSync(statePath) ? JSON.parse(fs.readFileSync(statePath, 'utf-8')) : { urls: {} };
let candidateUrls = [];
if (urlsFileArg) {
  const rawLines = fs.readFileSync(path.resolve(root, urlsFileArg), 'utf-8').split(/\r?\n/);
  candidateUrls = normalizeOwnedUrls(rawLines);
} else if (isAll || Object.keys(prevState.urls || {}).length === 0) {
  candidateUrls = normalizeOwnedUrls(sitemapEntries.map((x) => x.loc));
} else {
  const prevMap = prevState.urls || {};
  const changed = [];
  for (const entry of sitemapEntries) {
    if (!prevMap[entry.loc] || prevMap[entry.loc] !== entry.lastmod) {
      changed.push(entry.loc);
    }
  }
  for (const oldUrl of Object.keys(prevMap)) {
    if (!sitemapEntries.some((x) => x.loc === oldUrl)) {
      changed.push(oldUrl);
    }
  }
  candidateUrls = normalizeOwnedUrls(changed);
}

const rawKey = (process.env.INDEXNOW_KEY || '').trim();
const keyValid = /^[a-zA-Z0-9-]{8,128}$/.test(rawKey);
const keyFileDeployed = keyValid && fs.existsSync(path.join(distDir, `${rawKey}.txt`));

console.log(
  `[indexnow] indexable=${indexable}, mode=${isSubmit ? 'LIVE' : 'DRY-RUN'}, queued=${candidateUrls.length}/${sitemapEntries.length}, keyConfigured=${keyValid}, keyFileInDist=${keyFileDeployed}`
);
console.log('[indexnow] sample URLs:', candidateUrls.slice(0, 5));

if (!isSubmit) {
  console.log('[indexnow] Dry-run complete. No network requests sent.');
  process.exit(0);
}

// Guards before live submission
if (!indexable) {
  console.error('[indexnow] Refusing live submission while INDEXABLE=false.');
  process.exit(1);
}
if (!keyValid) {
  console.error('[indexnow] Refusing live submission: missing valid INDEXNOW_KEY (8-128 alnum/hyphen chars).');
  process.exit(1);
}
if (!keyFileDeployed) {
  console.error(`[indexnow] Refusing live submission: dist/${rawKey}.txt missing. Rebuild with INDEXNOW_KEY set.`);
  process.exit(1);
}
if (candidateUrls.length === 0) {
  console.log('[indexnow] No added, updated, or removed URLs detected since last submission.');
  process.exit(0);
}

async function postWithRetry(payload, attempt = 1) {
  const res = await fetch(ENDPOINT, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json; charset=utf-8' },
    body: JSON.stringify(payload),
  });
  if ((res.status === 429 || res.status >= 500) && attempt < 3) {
    await new Promise((r) => setTimeout(r, 1500 * attempt));
    return postWithRetry(payload, attempt + 1);
  }
  return { status: res.status, ok: res.ok, body: await res.text() };
}

const batches = [];
for (let i = 0; i < candidateUrls.length; i += MAX_URLS_PER_BATCH) {
  batches.push(candidateUrls.slice(i, i + MAX_URLS_PER_BATCH));
}

const results = [];
let allOk = true;
for (let idx = 0; idx < batches.length; idx++) {
  if (idx > 0) await new Promise((r) => setTimeout(r, 1000));
  const payload = {
    host: SITE_HOST,
    key: rawKey,
    keyLocation: `${SITE_ORIGIN}/${rawKey}.txt`,
    urlList: batches[idx],
  };
  const outcome = await postWithRetry(payload);
  results.push({ batch: idx + 1, count: batches[idx].length, ...outcome });
  if (!outcome.ok) allOk = false;
}

fs.writeFileSync(
  logPath,
  JSON.stringify(
    {
      timestamp: new Date().toISOString(),
      host: SITE_HOST,
      submittedCount: candidateUrls.length,
      results,
    },
    null,
    2
  ) + '\n',
  'utf-8'
);

if (allOk) {
  const nextUrls = {};
  for (const entry of sitemapEntries) nextUrls[entry.loc] = entry.lastmod;
  fs.writeFileSync(statePath, JSON.stringify({ updatedAt: new Date().toISOString(), urls: nextUrls }, null, 2) + '\n', 'utf-8');
} else {
  console.error('[indexnow] One or more batches failed. Inspect reports/indexnow-last-run.json.');
  process.exit(1);
}
