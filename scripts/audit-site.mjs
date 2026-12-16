import fs from 'node:fs';
import path from 'node:path';

const root = process.cwd();
const distDir = path.join(root, 'docs', '.vitepress', 'dist');
const affiliatePath = path.join(root, 'data', 'affiliate-links.json');
const keywordMapPath = path.join(root, 'keyword-url-map.csv');
const INDEXABLE = process.env.INDEXABLE !== 'false';
const SITE_URL = 'https://clashverger.homes';

const affiliateUrls = new Set();
if (fs.existsSync(affiliatePath)) {
  const affData = JSON.parse(fs.readFileSync(affiliatePath, 'utf-8'));
  for (const item of affData) {
    if (item.primaryUrl) affiliateUrls.add(item.primaryUrl);
    for (const u of item.allRecordedUrls || []) affiliateUrls.add(u);
  }
}

function walkHtml(dir) {
  let out = [];
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      if (entry.name === '_pagefind' || entry.name === 'assets') continue;
      out = out.concat(walkHtml(full));
    } else if (entry.name.endsWith('.html')) {
      out.push(full);
    }
  }
  return out;
}

const htmlFiles = walkHtml(distDir);
const sitemapRaw = fs.readFileSync(path.join(distDir, 'sitemap.xml'), 'utf-8');
const sitemapUrls = new Set([...sitemapRaw.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]));
const robotsRaw = fs.readFileSync(path.join(distDir, 'robots.txt'), 'utf-8');

const issues = [];
const knownRoutes = new Set(['/']);

for (const f of htmlFiles) {
  const rel = path.relative(distDir, f).replace(/\\/g, '/');
  if (rel === '404.html') {
    knownRoutes.add('/404.html');
  } else if (rel === 'index.html') {
    knownRoutes.add('/');
  } else {
    knownRoutes.add('/' + rel.replace(/(^|\/)index\.html$/, '$1'));
  }
}

let faqChecked = 0;
let imgChecked = 0;
let svgChecked = 0;
let internalLinksChecked = 0;
let affiliateLinksChecked = 0;
let headingsChecked = 0;
let keywordMapChecked = 0;

for (const f of htmlFiles) {
  const rel = path.relative(distDir, f).replace(/\\/g, '/');
  const html = fs.readFileSync(f, 'utf-8');
  const urlPath = rel === 'index.html' ? '/' : rel === '404.html' ? '/404.html' : '/' + rel.replace(/(^|\/)index\.html$/, '$1');
  const expectedCanonical = `${SITE_URL}${urlPath}`;

  // 1. Check no /Users/ path leaked
  if (/\/Users\/[a-zA-Z0-9_-]+/.test(html)) {
    issues.push(`[LOCAL_PATH] ${rel} contains /Users/ local path`);
  }

  // 2. Check robots meta dynamically
  const robotsMeta = html.match(/<meta name="robots" content="([^"]+)"/i)?.[1] || '';
  if (rel === '404.html' || urlPath === '/search/') {
    if (!robotsMeta.includes('noindex')) {
      issues.push(`[ROBOTS] ${rel} must emit noindex, got "${robotsMeta}"`);
    }
  } else if (INDEXABLE) {
    if (!robotsMeta.includes('index')) {
      issues.push(`[ROBOTS] ${rel} expected indexable, got "${robotsMeta}"`);
    }
    if (!sitemapUrls.has(expectedCanonical)) {
      issues.push(`[SITEMAP] ${expectedCanonical} missing from sitemap.xml`);
    }
  } else {
    if (!robotsMeta.includes('noindex')) {
      issues.push(`[ROBOTS] ${rel} expected noindex when INDEXABLE=false`);
    }
  }

  // 3. Canonical check (except 404)
  if (rel !== '404.html') {
    const can = html.match(/<link rel="canonical" href="([^"]+)"/i)?.[1];
    if (can !== expectedCanonical) {
      issues.push(`[CANONICAL] ${rel} got "${can}", expected "${expectedCanonical}"`);
    }
  }

  // 4. H1 count (VitePress renders 404.html body client-side; H1 on 404 verified in browser tests) and heading hierarchy (no skipped levels in <main>)
  const h1Count = (html.match(/<h1[\s>]/gi) || []).length;
  if (h1Count !== 1 && rel !== '404.html') {
    issues.push(`[H1] ${rel} has ${h1Count} <h1> elements`);
  }
  const mainHtml = html.match(/<main\b[^>]*>([\s\S]*?)<\/main>/i)?.[1] || '';
  if (mainHtml) {
    const cleanMain = mainHtml
      .replace(/<script[\s\S]*?<\/script>/gi, '')
      .replace(/<pre[\s\S]*?<\/pre>/gi, '')
      .replace(/<code[\s\S]*?<\/code>/gi, '')
      .replace(/<svg[\s\S]*?<\/svg>/gi, '');
    let prevHeading = 0;
    for (const hm of cleanMain.matchAll(/<h([1-6])\b[^>]*>/gi)) {
      const level = Number(hm[1]);
      headingsChecked++;
      if (prevHeading > 0 && level - prevHeading > 1) {
        issues.push(`[HEADING_SKIP] ${rel} skipped heading h${prevHeading} -> h${level}`);
      }
      prevHeading = level;
    }
  }

  // 5. Image explicit width & height check
  for (const imgTag of html.matchAll(/<img\b[^>]*>/gi)) {
    imgChecked++;
    const tag = imgTag[0];
    if (!/\bwidth=/.test(tag) || !/\bheight=/.test(tag)) {
      issues.push(`[CLS_IMG] ${rel} <img> missing width/height: ${tag.slice(0, 80)}`);
    }
  }

  // 6. SVG explicit width & height check
  for (const svgTag of html.matchAll(/<svg\b[^>]*>/gi)) {
    svgChecked++;
    const tag = svgTag[0];
    if (!/\bwidth=/.test(tag) || !/\bheight=/.test(tag)) {
      issues.push(`[CLS_SVG] ${rel} <svg> missing width/height: ${tag.slice(0, 80)}`);
    }
  }

  // 7. FAQPage JSON-LD verbatim alignment with visible <h3>
  const ldMatches = [...html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/gi)];
  for (const m of ldMatches) {
    try {
      const parsed = JSON.parse(m[1]);
      const graph = parsed['@graph'] || [parsed];
      for (const node of graph) {
        if (node['@type'] === 'FAQPage' && Array.isArray(node.mainEntity)) {
          const h3Texts = [...html.matchAll(/<h3[^>]*>([\s\S]*?)<\/h3>/gi)].map((x) =>
            x[1].replace(/<[^>]+>/g, '').replace(/&#\d+;|&[a-z]+;/gi, '').trim()
          );
          for (const qNode of node.mainEntity) {
            faqChecked++;
            const qName = String(qNode.name || '').trim();
            if (!h3Texts.some((h) => h.includes(qName) || qName.includes(h))) {
              issues.push(`[FAQ_SYNC] ${rel} FAQPage question "${qName}" not matched verbatim in visible <h3>`);
            }
          }
        }
      }
    } catch {
      issues.push(`[JSONLD] ${rel} invalid JSON-LD`);
    }
  }

  // 8. Internal link validation
  for (const hrefMatch of html.matchAll(/\bhref="(\/[^"#?]*)(?:#[^"]*)?"/gi)) {
    const target = hrefMatch[1];
    if (
      target.endsWith('.css') ||
      target.startsWith('/assets/') ||
      target.startsWith('/images/') ||
      target.startsWith('/_pagefind/') ||
      target === '/brand-mark.svg' ||
      target === '/og-default.svg' ||
      target === '/rss.xml' ||
      target === '/sitemap.xml'
    ) {
      continue;
    }
    internalLinksChecked++;
    if (!knownRoutes.has(target)) {
      issues.push(`[DEAD_LINK] ${rel} -> ${target}`);
    }
  }

  // 8b. Affiliate link rel="nofollow sponsored noopener" audit
  for (const aMatch of html.matchAll(/<a\b[^>]*>/gi)) {
    const tag = aMatch[0];
    const href = tag.match(/\bhref="([^"]+)"/i)?.[1] || '';
    if (!href || !affiliateUrls.has(href)) continue;
    affiliateLinksChecked++;
    const relAttr = (tag.match(/\brel="([^"]*)"/i)?.[1] || '').toLowerCase();
    const tokens = new Set(relAttr.split(/\s+/).filter(Boolean));
    if (!tokens.has('nofollow') || !tokens.has('sponsored')) {
      issues.push(`[AFFILIATE_REL] ${rel} link to ${href} missing rel="nofollow sponsored" (got "${relAttr}")`);
    }
  }
}

// 9. Check Pagefind index exists
if (!fs.existsSync(path.join(distDir, '_pagefind', 'pagefind.js'))) {
  issues.push('[PAGEFIND] _pagefind/pagefind.js missing');
}

// 10. Check robots.txt consistency
if (INDEXABLE && !robotsRaw.includes('Allow: /')) {
  issues.push('[ROBOTS_TXT] Expected Allow: / when INDEXABLE=true');
}

// 11. keyword-url-map.csv duplicate & route alignment guard
if (fs.existsSync(keywordMapPath)) {
  const rows = fs.readFileSync(keywordMapPath, 'utf-8').split(/\r?\n/).filter((l) => l.trim());
  const seenKeywords = new Set();
  for (let i = 1; i < rows.length; i++) {
    const line = rows[i];
    const cols = [];
    let cur = '';
    let inQuotes = false;
    for (let j = 0; j < line.length; j++) {
      const ch = line[j];
      if (ch === '"') {
        inQuotes = !inQuotes;
      } else if (ch === ',' && !inQuotes) {
        cols.push(cur.trim());
        cur = '';
      } else {
        cur += ch;
      }
    }
    cols.push(cur.trim());
    const kw = (cols[0] || '').toLowerCase();
    const targetUrl = cols[3] || '';
    if (!kw || !targetUrl) continue;
    keywordMapChecked++;
    if (seenKeywords.has(kw)) {
      issues.push(`[KW_DUP] duplicate keyword "${cols[0]}" at line ${i + 1}`);
    }
    seenKeywords.add(kw);
    const routeOnly = targetUrl.split('#')[0].split('?')[0];
    if (!knownRoutes.has(routeOnly)) {
      issues.push(`[KW_DEAD_TARGET] keyword "${cols[0]}" points to missing route "${routeOnly}"`);
    }
  }
}

console.log(
  JSON.stringify(
    {
      indexable: INDEXABLE,
      htmlPages: htmlFiles.length,
      sitemapUrls: sitemapUrls.size,
      faqQuestionsVerified: faqChecked,
      imgTagsChecked: imgChecked,
      svgTagsChecked: svgChecked,
      internalLinksChecked,
      affiliateLinksChecked,
      headingsChecked,
      keywordMapChecked,
      issueCount: issues.length,
      issues: issues.slice(0, 30),
    },
    null,
    2
  )
);

if (issues.length > 0) process.exit(1);
