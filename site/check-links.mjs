#!/usr/bin/env node
// Broken-link checker for the built site (built-ins only).
//   node site/check-links.mjs                       check site/dist on disk
//   node site/check-links.mjs --url http://127.0.0.1:4321   crawl a running server from /
//   node site/check-links.mjs --dir <dist>
// Checks every internal href/src (and #fragments), the sitemap, llms.txt and skills.json URLs.
// External links are listed, not fetched. Exit code 1 when anything is broken.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
const arg = (k, d) => { const i = args.indexOf(k); return i >= 0 && args[i + 1] ? args[i + 1] : d; };
const DIR = path.resolve(arg('--dir', path.join(HERE, 'dist')));
const BASE = arg('--url', null);
const SITE = 'https://skills.fruitlabs.online';

const broken = [];
const external = new Set();
const idsCache = new Map();

const decode = (s) => s.replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>');
const idsOf = (html) => new Set([...html.matchAll(/\sid="([^"]+)"/g)].map((m) => decode(m[1])));
function linksOf(html) {
  const out = [];
  const clean = html.replace(/<textarea[\s\S]*?<\/textarea>/g, '').replace(/<pre[\s\S]*?<\/pre>/g, (m) => m.replace(/href="[^"]*"/g, ''));
  for (const m of clean.matchAll(/<(a|link|script|img|source)\b[^>]*?\s(href|src)="([^"]*)"/g)) out.push(decode(m[3]));
  return out;
}

/* ---------- filesystem mode ---------- */
function fileFor(p) {
  const clean = decodeURIComponent(p);
  const full = path.join(DIR, clean);
  if (!full.startsWith(DIR)) return null;
  if (fs.existsSync(full) && fs.statSync(full).isFile()) return full;
  if (fs.existsSync(path.join(full, 'index.html'))) return path.join(full, 'index.html');
  if (fs.existsSync(`${full}.html`)) return `${full}.html`;
  return null;
}
function walk(d) { return fs.readdirSync(d, { withFileTypes: true }).flatMap((x) => (x.isDirectory() ? walk(path.join(d, x.name)) : [path.join(d, x.name)])); }

function checkInternal(from, href, getHtml) {
  let u;
  try { u = new URL(href, `${SITE}${from}`); } catch { broken.push([from, href, 'bad URL']); return; }
  if (u.origin !== SITE) { if (/^https?:/.test(u.protocol)) external.add(u.origin + u.pathname); return; }
  const target = getHtml(u.pathname);
  if (target === null) { broken.push([from, href, 'missing']); return; }
  if (u.hash && u.hash.length > 1 && target.html !== undefined) {
    const id = decodeURIComponent(u.hash.slice(1));
    if (!idsCache.has(u.pathname)) idsCache.set(u.pathname, idsOf(target.html));
    if (!idsCache.get(u.pathname).has(id)) broken.push([from, href, `no #${id}`]);
  }
}

async function main() {
  let pagesChecked = 0;
  if (!BASE) {
    if (!fs.existsSync(DIR)) { console.error(`No ${DIR}. Build first.`); process.exit(1); }
    const htmlCache = new Map();
    const get = (p) => {
      const f = fileFor(p); if (!f) return null;
      if (!f.endsWith('.html')) return {};
      if (!htmlCache.has(f)) htmlCache.set(f, fs.readFileSync(f, 'utf8'));
      return { html: htmlCache.get(f) };
    };
    for (const f of walk(DIR).filter((x) => x.endsWith('.html') && !x.startsWith(path.join(DIR, 'raw') + path.sep))) {
      let from = '/' + path.relative(DIR, f).split(path.sep).join('/');
      from = from.replace(/index\.html$/, '');
      const html = fs.readFileSync(f, 'utf8');
      for (const href of linksOf(html)) if (!/^(mailto|tel|javascript|data):/.test(href)) checkInternal(from, href, get);
      pagesChecked++;
    }
    // Machine-readable files: every site URL in them must exist.
    for (const [file, re] of [['sitemap.xml', /<loc>([^<]+)<\/loc>/g], ['llms.txt', /\]\((https?:[^)]+)\)/g], ['skills.json', /"(?:raw_url|page_url)": "([^"]+)"/g], ['feed.xml', /<link>([^<]+)<\/link>/g]]) {
      const p = path.join(DIR, file);
      if (!fs.existsSync(p)) { broken.push([file, '', 'file missing']); continue; }
      for (const m of fs.readFileSync(p, 'utf8').matchAll(re)) checkInternal(`/${file}`, m[1], get);
    }
  } else {
    // HTTP crawl from /
    const base = BASE.replace(/\/$/, '');
    const seen = new Set(['/']);
    const queue = ['/'];
    const cache = new Map();
    const fetchPage = async (p) => {
      if (cache.has(p)) return cache.get(p);
      const res = await fetch(base + p, { redirect: 'follow' });
      const type = res.headers.get('content-type') || '';
      const val = res.ok ? (type.includes('text/html') ? { html: await res.text() } : (await res.arrayBuffer(), {})) : null;
      cache.set(p, val);
      return val;
    };
    // Pre-fetch everything linked, breadth first.
    while (queue.length) {
      const p = queue.shift();
      const page = await fetchPage(p);
      if (!page?.html || p.startsWith('/raw/')) continue;
      pagesChecked++;
      for (const href of linksOf(page.html)) {
        let u; try { u = new URL(href, `${SITE}${p}`); } catch { continue; }
        if (u.origin !== SITE) continue;
        await fetchPage(u.pathname);
        if (!seen.has(u.pathname)) { seen.add(u.pathname); queue.push(u.pathname); }
      }
    }
    for (const [p, page] of cache) {
      if (!page?.html || p.startsWith('/raw/')) continue;
      for (const href of linksOf(page.html)) if (!/^(mailto|tel|javascript|data):/.test(href)) checkInternal(p, href, (q) => cache.get(q) ?? null);
    }
    const missingSitemap = [];
    const sm = await (await fetch(`${base}/sitemap.xml`)).text();
    for (const m of sm.matchAll(/<loc>([^<]+)<\/loc>/g)) { const p = new URL(m[1]).pathname; if (!(await fetchPage(p))) missingSitemap.push(p); }
    for (const p of missingSitemap) broken.push(['/sitemap.xml', p, 'missing']);
    const notCrawled = [...sm.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => new URL(m[1]).pathname).filter((p) => !seen.has(p));
    if (notCrawled.length) console.log(`Note: ${notCrawled.length} sitemap page(s) are not linked from any page: ${notCrawled.slice(0, 5).join(', ')}${notCrawled.length > 5 ? ' …' : ''}`);
  }

  console.log(`Checked ${pagesChecked} pages${BASE ? ` at ${BASE}` : ` in ${path.relative(process.cwd(), DIR) || DIR}`}. External links (not fetched): ${external.size}.`);
  if (broken.length) {
    console.log(`\n${broken.length} broken link(s):`);
    for (const [from, href, why] of broken.slice(0, 200)) console.log(`  ${from} -> ${href}  (${why})`);
    process.exit(1);
  }
  console.log('No broken internal links.');
}
main().catch((err) => { console.error(err); process.exit(1); });
