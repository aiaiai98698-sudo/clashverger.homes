import fs from 'node:fs';
import path from 'node:path';

const root = process.cwd();
const docsDir = path.join(root, 'docs');
const distDir = path.join(root, 'docs', '.vitepress', 'dist');
const dataDir = path.join(root, 'data');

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

const mdFiles = walk(docsDir, '.md');
const htmlFiles = walk(distDir, '.html');
const issues = [];

// 1. Check Markdown rules: no bare URLs next to CJK punctuation, no duplicate H2
for (const mdPath of mdFiles) {
  const rel = path.relative(docsDir, mdPath).replace(/\\/g, '/');
  const raw = fs.readFileSync(mdPath, 'utf-8');
  const body = raw.replace(/^---[\s\S]*?---\n/, '');

  // Bare URL touching CJK punctuation
  if (/https?:\/\/[^\s)>"']+[。，；！？、）】]/.test(body)) {
    issues.push(`[BARE_URL_CJK] ${rel} has bare URL adjacent to CJK punctuation`);
  }

  // Duplicate H2 check
  const h2s = [...body.matchAll(/^##\s+(.+)$/gm)].map((m) => m[1].trim());
  const seenH2 = new Set();
  for (const h of h2s) {
    if (seenH2.has(h)) {
      issues.push(`[DUP_H2] ${rel} has duplicate H2 "${h}"`);
    }
    seenH2.add(h);
  }
}

// 2. Check rendered HTML: 0 unparsed **, 0 raw ISO T00:00:00.000Z, 0 raw internal English enums in badges
for (const htmlPath of htmlFiles) {
  const rel = path.relative(distDir, htmlPath).replace(/\\/g, '/');
  const html = fs.readFileSync(htmlPath, 'utf-8');
  const mainMatch = html.match(/<main[^>]*>([\s\S]*?)<\/main>/i);
  const mainHtml = mainMatch ? mainMatch[1] : html;
  // Strip <script> and <pre><code>
  const textOnly = mainHtml
    .replace(/<script[\s\S]*?<\/script>/gi, '')
    .replace(/<pre[\s\S]*?<\/pre>/gi, '')
    .replace(/<code[\s\S]*?<\/code>/gi, '')
    .replace(/<[^>]+>/g, ' ');

  if (/\*\*[^\s*][^*]*\*\*/.test(textOnly)) {
    issues.push(`[UNPARSED_BOLD] ${rel} has unparsed ** in visible text`);
  }
  if (/T00:00:00\.000Z/.test(textOnly)) {
    issues.push(`[RAW_ISO_DATE] ${rel} leaked raw T00:00:00.000Z`);
  }
  if (/>\s*(user_supplied|vendor_reported|review-required|editorial)\s*</i.test(mainHtml)) {
    issues.push(`[RAW_ENUM] ${rel} leaked unlocalized internal enum badge`);
  }
  if (/\b(user_supplied|vendor_reported|conditional_onetime_only|archiveStatus)\b/i.test(textOnly)) {
    issues.push(`[RAW_ENUM_TEXT] ${rel} leaked raw internal enum/schema key in visible prose`);
  }
}

// 3. Check Guangsuyun exact affiliate link & disclosure
const gsyHtml = fs.readFileSync(path.join(distDir, 'brands', 'guangsuyun', 'index.html'), 'utf-8');
if (!gsyHtml.includes('https://sahude.gsyvipaff.com/#/?code=keqgvT5Y')) {
  issues.push('[AFFILIATE_GSY] Guangsuyun exact affiliate URL missing');
}
if (!gsyHtml.includes('nofollow sponsored noopener')) {
  issues.push('[AFFILIATE_REL] Guangsuyun CTA missing rel="nofollow sponsored noopener"');
}

// 4. Count total Chinese characters across static Markdown
let totalCjkChars = 0;
for (const mdPath of mdFiles) {
  const raw = fs.readFileSync(mdPath, 'utf-8');
  const cjk = raw.match(/[\u4e00-\u9fff]/g);
  totalCjkChars += cjk ? cjk.length : 0;
}

const gsyMd = fs.readFileSync(path.join(docsDir, 'brands', 'guangsuyun', 'index.md'), 'utf-8');
const gsyCjkCount = (gsyMd.match(/[\u4e00-\u9fff]/g) || []).length;

console.log(
  JSON.stringify(
    {
      markdownFiles: mdFiles.length,
      htmlFiles: htmlFiles.length,
      totalChineseCharacters: totalCjkChars,
      guangsuyunChineseCharacters: gsyCjkCount,
      issueCount: issues.length,
      issues: issues.slice(0, 30),
    },
    null,
    2
  )
);

if (issues.length > 0) process.exit(1);
