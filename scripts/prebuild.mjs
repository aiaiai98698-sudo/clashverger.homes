import fs from 'node:fs';
import path from 'node:path';

const root = process.cwd();
const indexable = process.env.INDEXABLE !== 'false';
const robotsPath = path.join(root, 'docs', 'public', 'robots.txt');
const headersPath = path.join(root, 'docs', 'public', '_headers');

// Keep tracked docs/public/robots.txt in permanent production defaults;
// temporary INDEXABLE=false staging overrides are applied cleanly on dist/ in postbuild.mjs.
const prodRobotsContent = `User-agent: *\nAllow: /\n\nSitemap: https://clashverger.homes/sitemap.xml\n`;
fs.writeFileSync(robotsPath, prodRobotsContent, 'utf-8');

if (fs.existsSync(headersPath)) {
  const headersRaw = fs.readFileSync(headersPath, 'utf-8');
  if (/X-Robots-Tag:\s*noindex/i.test(headersRaw)) {
    throw new Error('_headers must NOT contain X-Robots-Tag: noindex in production defaults');
  }
}

console.log(`[prebuild] indexable=${indexable}, verified public robots.txt & _headers defaults`);
