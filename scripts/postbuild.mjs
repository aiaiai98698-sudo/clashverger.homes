import fs from 'node:fs';
import path from 'node:path';

const root = process.cwd();
const docsDir = path.join(root, 'docs');
const distDir = path.join(root, 'docs', '.vitepress', 'dist');
const dataDir = path.join(root, 'data');
const SITE_URL = 'https://clashverger.homes';
const INDEXABLE = process.env.INDEXABLE !== 'false';

function walk(dir, ext) {
  let out = [];
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      if (entry.name.startsWith('.') || entry.name === '_pagefind') continue;
      out = out.concat(walk(full, ext));
    } else if (entry.name.endsWith(ext)) {
      out.push(full);
    }
  }
  return out;
}

function parseFrontmatterDateAndNoindex(mdPath) {
  const raw = fs.readFileSync(mdPath, 'utf-8');
  const fmMatch = raw.match(/^---\n([\s\S]*?)\n---/);
  if (!fmMatch) return { dateModified: '2026-12-16', noindex: false, title: '', desc: '' };
  const fm = fmMatch[1];
  const dm = fm.match(/^dateModified:\s*["']?([^"'\n]+)["']?/m);
  const dp = fm.match(/^datePublished:\s*["']?([^"'\n]+)["']?/m);
  const ni = fm.match(/^noindex:\s*(true|false)/m);
  const tt = fm.match(/^title:\s*["']?([^"'\n]+)["']?/m);
  const ds = fm.match(/^description:\s*["']?([^"'\n]+)["']?/m);
  return {
    dateModified: (dm?.[1] || dp?.[1] || '2026-12-16').slice(0, 10),
    noindex: ni?.[1] === 'true',
    title: tt?.[1] || '',
    desc: ds?.[1] || '',
  };
}

function escapeXml(str) {
  return str
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&apos;');
}

const mdFiles = walk(docsDir, '.md');
const urlEntries = [];

for (const mdPath of mdFiles) {
  const rel = path.relative(docsDir, mdPath).replace(/\\/g, '/');
  if (rel === '404.md') continue;
  const meta = parseFrontmatterDateAndNoindex(mdPath);
  let urlPath = '/';
  if (rel !== 'index.md') {
    urlPath = '/' + rel.replace(/(^|\/)index\.md$/, '$1').replace(/\.md$/, '/');
  }
  if (meta.noindex || urlPath === '/search/') continue;
  const htmlPath = path.join(distDir, rel === 'index.md' ? 'index.html' : rel.replace(/\.md$/, '.html'));
  if (!fs.existsSync(htmlPath)) continue;

  urlEntries.push({
    loc: `${SITE_URL}${urlPath}`,
    lastmod: meta.dateModified,
    title: meta.title,
    desc: meta.desc,
  });
}

urlEntries.sort((a, b) => a.loc.localeCompare(b.loc));

// 1. sitemap.xml
const sitemapXml = INDEXABLE
  ? `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urlEntries
      .map((u) => `  <url>\n    <loc>${escapeXml(u.loc)}</loc>\n    <lastmod>${u.lastmod}</lastmod>\n  </url>`)
      .join('\n')}\n</urlset>\n`
  : `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"></urlset>\n`;

fs.writeFileSync(path.join(distDir, 'sitemap.xml'), sitemapXml, 'utf-8');

// 2. rss.xml (top 30 core & brand updates)
const rssItems = urlEntries
  .filter((u) => u.title && !u.loc.endsWith('/sitemap/'))
  .slice(0, 30)
  .map(
    (u) => `    <item>\n      <title>${escapeXml(u.title)}</title>\n      <link>${escapeXml(u.loc)}</link>\n      <guid>${escapeXml(u.loc)}</guid>\n      <pubDate>${new Date(`${u.lastmod}T00:00:00+08:00`).toUTCString()}</pubDate>\n      <description>${escapeXml(u.desc)}</description>\n    </item>`
  )
  .join('\n');

const rssXml = `<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0">\n  <channel>\n    <title>clash订阅软件</title>\n    <link>${SITE_URL}/</link>\n    <description>中文Clash客户端知识库、订阅兼容研究与机场消费决策平台</description>\n    <language>zh-CN</language>\n${rssItems}\n  </channel>\n</rss>\n`;
fs.writeFileSync(path.join(distDir, 'rss.xml'), rssXml, 'utf-8');

// 3. llms.txt (auxiliary GEO index)
const brands = JSON.parse(fs.readFileSync(path.join(dataDir, 'brands.json'), 'utf-8'));
const clients = JSON.parse(fs.readFileSync(path.join(dataDir, 'clients.json'), 'utf-8'));
const llmsTxt = [
  '# clash订阅软件 (clashverger.homes)',
  '',
  '> 独立中文网络订阅客户端知识库、Clash兼容研究与消费决策平台。注：本文件仅作辅助结构索引，不作为搜索引擎或 AI 收录保证。',
  '',
  '## 核心栏目',
  `- 首页工作台: ${SITE_URL}/`,
  `- 订阅软件大全 (28款): ${SITE_URL}/software/`,
  `- Clash订阅知识: ${SITE_URL}/subscription/`,
  `- 第一主推品牌光速云: ${SITE_URL}/brands/guangsuyun/`,
  `- 34家品牌数据库: ${SITE_URL}/brands/`,
  `- 客观价格排行: ${SITE_URL}/plans/ranking/`,
  `- 交互选择工具 (10项): ${SITE_URL}/tools/`,
  `- AI短剧与AI漫剧专题: ${SITE_URL}/ai/short-drama/`,
  '',
  '## 收录品牌列表 (34家)',
  ...brands.map((b) => `- ${b.name} (${b.archiveStatus === 'historical' ? '历史档案' : b.tierLabel}): ${SITE_URL}${b.canonicalUrl}`),
  '',
  '## 收录客户端列表 (28款)',
  ...clients.map((c) => `- ${c.name} (${c.platforms.join('/')}): ${SITE_URL}${c.canonicalUrl}`),
].join('\n');
fs.writeFileSync(path.join(distDir, 'llms.txt'), llmsTxt + '\n', 'utf-8');

// 4. Public sanitized entity summary JSON
const publicSummary = {
  siteName: 'clash订阅软件',
  domain: SITE_URL,
  generatedAt: '2026-12-16',
  indexable: INDEXABLE,
  counts: {
    indexableUrls: urlEntries.length,
    brands: brands.length,
    clients: clients.length,
  },
};
fs.writeFileSync(path.join(distDir, 'data-summary.json'), JSON.stringify(publicSummary, null, 2) + '\n', 'utf-8');

// 5. Environment-specific built robots.txt, Cloudflare _headers override, and Apache .htaccess copy
const distRobots = INDEXABLE
  ? `User-agent: *\nAllow: /\n\nSitemap: ${SITE_URL}/sitemap.xml\n`
  : `User-agent: *\nDisallow: /\n`;
fs.writeFileSync(path.join(distDir, 'robots.txt'), distRobots, 'utf-8');

const distHeadersPath = path.join(distDir, '_headers');
if (!INDEXABLE && fs.existsSync(distHeadersPath)) {
  const existing = fs.readFileSync(distHeadersPath, 'utf-8');
  if (!/X-Robots-Tag:/i.test(existing)) {
    fs.writeFileSync(distHeadersPath, existing.trimEnd() + '\n\n/*\n  X-Robots-Tag: noindex, nofollow\n', 'utf-8');
  }
}

const htaccessSrc = path.join(root, 'deploy', 'apache', '.htaccess');
if (fs.existsSync(htaccessSrc)) {
  fs.copyFileSync(htaccessSrc, path.join(distDir, '.htaccess'));
}

// 6. Zero-placeholder build-time verification files & IndexNow public key file
const verificationFiles = [];
const indexNowKey = (process.env.INDEXNOW_KEY || '').trim();
if (INDEXABLE && /^[a-zA-Z0-9-]{8,128}$/.test(indexNowKey)) {
  fs.writeFileSync(path.join(distDir, `${indexNowKey}.txt`), `${indexNowKey}\n`, 'utf-8');
  verificationFiles.push(`${indexNowKey}.txt`);
}
const googleFile = (process.env.SITE_VERIFY_GOOGLE_FILE || '').trim();
if (/^google[a-zA-Z0-9_-]+\.html$/.test(googleFile)) {
  fs.writeFileSync(path.join(distDir, googleFile), `google-site-verification: ${googleFile}\n`, 'utf-8');
  verificationFiles.push(googleFile);
}
const bingXml = (process.env.SITE_VERIFY_BING_XML || '').trim();
if (/^[a-zA-Z0-9]{16,64}$/.test(bingXml)) {
  fs.writeFileSync(
    path.join(distDir, 'BingSiteAuth.xml'),
    `<?xml version="1.0"?>\n<users>\n\t<user>${bingXml}</user>\n</users>\n`,
    'utf-8'
  );
  verificationFiles.push('BingSiteAuth.xml');
}
const baiduFile = (process.env.SITE_VERIFY_BAIDU_FILE || '').trim();
const baiduToken = (process.env.SITE_VERIFY_BAIDU_FILE_TOKEN || '').trim();
if (/^baidu_verify_[a-zA-Z0-9_-]+\.html$/.test(baiduFile) && /^[a-zA-Z0-9_-]+$/.test(baiduToken)) {
  fs.writeFileSync(path.join(distDir, baiduFile), `${baiduToken}\n`, 'utf-8');
  verificationFiles.push(baiduFile);
}

console.log(
  `[postbuild] indexable=${INDEXABLE}, sitemap=${urlEntries.length} URLs, rss, llms.txt, data-summary.json, verifyFiles=${verificationFiles.length}`
);
