#!/usr/bin/env node
// Fruit Labs Skills static site builder. Node 20+, built-ins only.
//   node site/build.mjs                 build from the repo into site/dist
//   node site/build.mjs --root <dir>    read domains/, templates/, CHANGELOG.md, version.json from <dir>
//   node site/build.mjs --out <dir>     write somewhere else
// It reads whatever exists at build time and warns (never fails) on incomplete skills.

import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { splitFrontmatter, render, escapeHtml as e, plainText } from './lib/markdown.mjs';
import { makeOutputs, REPO, SITE } from './assets/install-core.mjs';
import { heroScene } from './lib/hero.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
const arg = (k, d) => { const i = args.indexOf(k); return i >= 0 && args[i + 1] ? args[i + 1] : d; };
const ROOT = path.resolve(arg('--root', path.join(HERE, '..')));
const OUT = path.resolve(arg('--out', path.join(HERE, 'dist')));
const BRANCH = 'main';
const GH = `https://github.com/${REPO}`;
const t0 = Date.now();
const warnings = [];
const warn = (m) => warnings.push(m);

/* ---------------- helpers ---------------- */
const read = (p) => fs.readFileSync(p, 'utf8');
const exists = (p) => fs.existsSync(p);
const readJson = (p) => JSON.parse(read(p));
const isDir = (p) => exists(p) && fs.statSync(p).isDirectory();
const sha256 = (buf) => crypto.createHash('sha256').update(buf).digest('hex');
const posix = (p) => p.split(path.sep).join('/');
const IGNORE = /(^|\/)(\.DS_Store|Thumbs\.db|__pycache__|\.git|node_modules)(\/|$)|\.pyc$/;
function walk(dir, base = dir) {
  const out = [];
  for (const ent of fs.readdirSync(dir, { withFileTypes: true }).sort((a, b) => (a.name < b.name ? -1 : 1))) {
    const full = path.join(dir, ent.name);
    const rel = posix(path.relative(base, full));
    if (IGNORE.test(rel)) continue;
    if (ent.isSymbolicLink()) { warn(`Skipped symlink ${posix(path.relative(ROOT, full))}`); continue; }
    if (ent.isDirectory()) out.push(...walk(full, base));
    else if (ent.isFile()) out.push(rel);
  }
  return out.sort();
}
function write(rel, content) {
  const p = path.join(OUT, rel);
  fs.mkdirSync(path.dirname(p), { recursive: true });
  fs.writeFileSync(p, content);
}
const pages = [];
function page(urlPath, html, { sitemap = true } = {}) {
  const rel = urlPath.endsWith('/') ? `${urlPath}index.html` : urlPath;
  write(rel.replace(/^\//, ''), html);
  if (sitemap) pages.push(urlPath);
}
const SPECIAL = { '3d': '3D', ai: 'AI', ui: 'UI', ux: 'UX', qa: 'QA', cms: 'CMS', devops: 'DevOps', seo: 'SEO', elevenlabs: 'ElevenLabs', api: 'API', cli: 'CLI', ar: 'AR', vr: 'VR', sql: 'SQL', html5: 'HTML5', mv3: 'MV3', sfx: 'SFX', ci: 'CI', cd: 'CD', '4k': '4K', wsl2: 'WSL2', ios: 'iOS', macos: 'macOS' };
const titleCase = (slug) => slug.split('-').map((w, i) => SPECIAL[w] || (i && ['and', 'or', 'of', 'to', 'for', 'the'].includes(w) ? w : w[0].toUpperCase() + w.slice(1))).join(' ');
const firstParagraph = (md) => {
  const lines = md.split('\n'); const p = [];
  for (const l of lines) {
    if (/^\s*$/.test(l)) { if (p.length) break; continue; }
    if (/^\s*(#|[-*+] |\d+\. |```|\||>)/.test(l)) { if (p.length) break; continue; }
    p.push(l.trim());
  }
  return plainText(p.join(' '));
};
const clip = (s, n) => (s.length > n ? s.slice(0, n - 1).replace(/\s+\S*$/, '').replace(/[\s,;:.(–-]+$/, '') + '…' : s);
const isoDate = (d) => { const m = /^(\d{4}-\d{2}-\d{2})/.exec(String(d || '')); return m ? m[1] : null; };
const COLORS = ['grape', 'cherry', 'tangerine', 'blueberry', 'kiwi', 'plum'];

/* ---------------- data ---------------- */
const agentsData = readJson(path.join(HERE, 'data/agents.json'));
const AGENTS = agentsData.agents;
const bundlesData = readJson(path.join(HERE, 'data/bundles.json'));
const overrides = readJson(path.join(HERE, 'data/overrides.json'));
const version = exists(path.join(ROOT, 'version.json')) ? readJson(path.join(ROOT, 'version.json')).version : null;
const WORKS = AGENTS.filter((a) => a.id !== 'other').map((a) => a.name);

/* ---------------- content scan ---------------- */
const domains = [];
const domainsDir = path.join(ROOT, 'domains');
const dirNames = isDir(domainsDir) ? fs.readdirSync(domainsDir).filter((d) => !d.startsWith('.') && isDir(path.join(domainsDir, d))).sort() : [];
if (!dirNames.length) warn(`No domains found in ${domainsDir}`);

for (const [di, slug] of dirNames.entries()) {
  const dDir = path.join(domainsDir, slug);
  const readme = exists(path.join(dDir, 'README.md')) ? read(path.join(dDir, 'README.md')) : '';
  const cheat = exists(path.join(dDir, 'CHEATSHEET.md')) ? read(path.join(dDir, 'CHEATSHEET.md')) : '';
  const notice = exists(path.join(dDir, 'NOTICE.md')) ? read(path.join(dDir, 'NOTICE.md')) : '';
  const rbody = splitFrontmatter(readme).body;
  const h1 = /^#\s+(.+)$/m.exec(rbody);
  const title = h1 ? plainText(h1[1]) : titleCase(slug);
  const summary = readme ? firstParagraph(rbody.replace(/^#\s+.+$/m, '')) : '';
  const readmeLevels = {};
  for (const m of rbody.matchAll(/^\s*[-*]\s+\*\*([a-z0-9-]+)\*\*\s*\(([a-z-]+)\)/gm)) readmeLevels[m[1]] = m[2];
  if (!readme) warn(`${slug}: no README.md`);
  if (!cheat) warn(`${slug}: no CHEATSHEET.md`);
  const credit = overrides.credits?.[slug] || null;
  const domain = { slug, title, summary, readme: rbody, cheat, notice, credit, color: COLORS[di % COLORS.length], skills: [], extraFiles: ['README.md', 'CHEATSHEET.md', 'NOTICE.md', ...(credit?.licenseFile ? [credit.licenseFile] : [])].filter((f) => exists(path.join(dDir, f))) };

  const sDir = path.join(dDir, 'skills');
  const sNames = isDir(sDir) ? fs.readdirSync(sDir).filter((d) => !d.startsWith('.') && isDir(path.join(sDir, d))).sort() : [];
  for (const folder of sNames) {
    const dir = path.join(sDir, folder);
    const skillFile = path.join(dir, 'SKILL.md');
    if (!exists(skillFile)) { warn(`${slug}/${folder}: no SKILL.md, skipped`); continue; }
    const raw = read(skillFile);
    const fm = splitFrontmatter(raw);
    if (fm.error) warn(`${slug}/${folder}: frontmatter error: ${fm.error}`);
    if (!fm.hasFrontmatter) warn(`${slug}/${folder}: no frontmatter`);
    const d = fm.data || {};
    const meta = d.metadata && typeof d.metadata === 'object' && !Array.isArray(d.metadata) ? d.metadata : {};
    const name = String(d.name || folder);
    if (name !== folder) warn(`${slug}/${folder}: frontmatter name "${name}" differs from the folder`);
    const description = String(d.description || '').replace(/\s+/g, ' ').trim();
    if (!description) warn(`${slug}/${folder}: no description`);
    const author = meta.author ? String(meta.author) : null;
    const thirdParty = !!credit || (!!author && author !== 'Fruit Labs');
    let level = meta.level || overrides.skills?.[name]?.level || readmeLevels[name] || null;
    if (thirdParty) level = 'third-party';
    if (level && !['proven', 'starter', 'third-party'].includes(level)) { warn(`${slug}/${folder}: unknown level "${level}"`); level = null; }
    if (!level) warn(`${slug}/${folder}: no level (add metadata.level or an override)`);
    if (meta.domain && meta.domain !== slug) warn(`${slug}/${folder}: metadata.domain "${meta.domain}" differs from the folder`);
    const lineCount = raw.split('\n').length;
    if (lineCount > 300 && !thirdParty) warn(`${slug}/${folder}: SKILL.md has ${lineCount} lines (limit 300)`);
    const files = walk(dir).map((rel) => { const buf = fs.readFileSync(path.join(dir, rel)); return { path: rel, sha256: sha256(buf), bytes: buf.length }; });
    const folderHash = sha256(files.map((f) => `${f.sha256}  ${f.path}\n`).join(''));
    const t = /^#\s+(.+)$/m.exec(fm.body);
    domain.skills.push({
      id: `${slug}/${folder}`, name, folder, domain: slug, dir, raw, body: fm.body, title: t ? plainText(t[1]) : titleCase(name),
      description, level, thirdParty, author: author || (thirdParty ? credit?.by : 'Fruit Labs'),
      license: d.license || null, compatibility: d.compatibility ? String(d.compatibility) : null,
      version: meta.version ? String(meta.version) : d.version ? String(d.version) : null,
      last_verified: isoDate(meta.last_verified), files, sha256: folderHash, lines: lineCount,
      path: `domains/${slug}/skills/${folder}`,
    });
  }
  if (!domain.skills.length) warn(`${slug}: no skills yet (domain page still built)`);
  domains.push(domain);
}
const SKILLS = domains.flatMap((d) => d.skills);
const byName = new Map();
for (const s of SKILLS) { if (byName.has(s.name)) warn(`Duplicate skill name "${s.name}": ${byName.get(s.name).id} and ${s.id}`); else byName.set(s.name, s); }

const url = {
  domain: (d) => `/domains/${d}/`,
  skill: (s) => `/domains/${s.domain}/skills/${s.folder}/`,
  ref: (s, f) => `/domains/${s.domain}/skills/${s.folder}/${f.replace(/\.md$/i, '')}/`,
  raw: (s, f = 'SKILL.md') => `/raw/${s.domain}/${s.folder}/${f}`,
  ghRaw: (p) => `https://raw.githubusercontent.com/${REPO}/${BRANCH}/${p}`,
  ghBlob: (p) => `${GH}/blob/${BRANCH}/${p}`,
  ghTree: (p) => `${GH}/tree/${BRANCH}/${p}`,
  cheat: (d) => `/cheatsheets/${d}/`,
};

/* ---------------- skills.json (also the picker's catalog) ---------------- */
const skillsJson = {
  name: 'Fruit Labs Skills',
  site: SITE,
  repo: GH,
  ref: BRANCH,
  version,
  generated: new Date().toISOString(),
  archive: `https://codeload.github.com/${REPO}/tar.gz/refs/heads/${BRANCH}`,
  hash_note: 'files[].sha256 is the sha256 of each file. sha256 is the sha256 of the lines "<file sha256>  <path>\\n" for all files, sorted by path.',
  count: SKILLS.length,
  domains: domains.map((d) => ({ slug: d.slug, title: d.title, summary: d.summary, skills: d.skills.length, page_url: SITE + url.domain(d.slug), ...(d.credit ? { credit: `${d.credit.by} (${d.credit.license})` } : {}) })),
  skills: SKILLS.map((s) => ({
    id: s.id, name: s.name, title: s.title, domain: s.domain, domain_title: domains.find((d) => d.slug === s.domain).title,
    description: s.description, level: s.level, third_party: s.thirdParty, author: s.author, license: s.license,
    version: s.version, last_verified: s.last_verified, path: s.path,
    raw_url: SITE + url.raw(s), github_raw_url: url.ghRaw(`${s.path}/SKILL.md`), page_url: SITE + url.skill(s),
    sha256: s.sha256, files: s.files,
  })),
};

/* ---------------- layout ---------------- */
const BERRIES = (cls) => `<svg class="${cls}" viewBox="0 0 100 100" aria-hidden="true" focusable="false"><circle class="b1" cx="36" cy="62" r="24"/><circle class="b2" cx="64" cy="62" r="24"/><circle class="b3" cx="50" cy="40" r="24"/><path class="leaf" d="M50 16C56 4 72 4 78 10C70 19 58 21 50 16Z"/></svg>`;
const MARK = '<svg viewBox="0 0 100 100" aria-hidden="true" focusable="false"><circle cx="36" cy="62" r="26" fill="#E5243B"/><circle cx="64" cy="62" r="26" fill="#F07A00"/><circle cx="50" cy="38" r="26" fill="#7A4DFF"/><path d="M50 12C57 0 75 1 81 8C72 18 59 19 50 12Z" fill="#22A34A"/></svg>';
const THEME_JS = "try{var t=localStorage.getItem('theme');if(t==='dark'||t==='light')document.documentElement.dataset.theme=t}catch(e){}";
const THEME_HASH = crypto.createHash('sha256').update(THEME_JS).digest('base64');
const assetV = {};
const NAV = [['Domains', '/domains/'], ['Install', '/install/'], ['Guides', '/guides/'], ['Cheatsheets', '/cheatsheets/']];

function layout({ title, description = '', path: p, body, nav = '', head = '', bodyClass = '' }) {
  const full = p === '/' ? 'Fruit Labs Skills: expert skills for every field, for any AI' : `${title} · Fruit Labs Skills`;
  const desc = clip(description || 'Expert skills for every field, for any AI agent. Learned from real-time work across every field.', 300);
  return `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${e(full)}</title>
<meta name="description" content="${e(desc)}">
<link rel="canonical" href="${SITE}${p}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Fruit Labs Skills">
<meta property="og:title" content="${e(full)}">
<meta property="og:description" content="${e(desc)}">
<meta property="og:url" content="${SITE}${p}">
<meta property="og:image" content="${SITE}/assets/og.png?v=${assetV.og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Fruit Skills: give your AI expert skills">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F3F3F6" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0B0B0D" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="Fruit Labs Skills changelog" href="/feed.xml">
<link rel="preload" href="/assets/dm-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v=${assetV.css}">
<script>${THEME_JS}</script>
<script type="module" src="/assets/app.js?v=${assetV.js}"></script>
<noscript><style>#theme,.menu-btn,[data-copy],[data-print]{display:none!important}@media(max-width:860px){.top{position:static;flex-wrap:wrap;height:auto;padding:8px 14px;border-radius:30px}.nav{display:flex;order:9;width:100%;gap:0;justify-content:space-between}.nav a{padding:7px 5px;font-size:14px}}</style></noscript>
${head}</head>
<body${bodyClass ? ` class="${bodyClass}"` : ''}>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <button class="icon-btn menu-btn" id="menu" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="side"><svg class="i-open" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg><svg class="i-close" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
  <a class="brand" href="/">${MARK}<span>Fruit Skills</span></a>
  <nav class="nav" aria-label="Main">${NAV.map(([n, h]) => `<a href="${h}"${nav === h ? ' aria-current="page"' : ''}>${n}</a>`).join('')}</nav>
  <a class="icon-btn" id="search" href="/domains/" aria-label="Search skills"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg></a>
  <button class="icon-btn" id="theme" type="button" aria-label="Switch colour theme" aria-pressed="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5Z"/></svg></button>
</header>
<nav class="side" id="side" aria-label="All pages"><p>Pages</p>${NAV.map(([n, h]) => `<a href="${h}"${p === h ? ' aria-current="page"' : ''}>${n}</a>`).join('')}<a href="/guides/templates/"${p === '/guides/templates/' ? ' aria-current="page"' : ''}>Project templates</a><a href="${GH}">GitHub</a><p>Domains</p>${domains.map((d) => `<a class="dom" href="${url.domain(d.slug)}"${p === url.domain(d.slug) ? ' aria-current="page"' : ''}><i class="sdot dot-${d.color}"></i>${e(d.title)}<span>${d.skills.length}</span></a>`).join('')}</nav>
<main id="main" tabindex="-1" class="wrap">
${body}
</main>
<footer class="foot">
  <div><a class="brand" href="/">${MARK}<span>Fruit Skills</span></a><p><a href="https://fruitlabs.online">By Fruit Labs</a> · <a href="https://www.vishwanath.space">Founder portfolio</a></p></div>
  <nav aria-label="Footer"><a href="${GH}">GitHub</a><a href="${GH}/blob/${BRANCH}/LICENSE">MIT licence</a><a href="/changelog/">Changelog</a><a href="/feed.xml">RSS</a><a href="/skills.json">skills.json</a><a href="/llms.txt">llms.txt</a></nav>
</footer>
<dialog class="palette" id="palette" aria-label="Search skills">${searchBox('q-palette')}</dialog>
<div id="live" class="sr-only" aria-live="polite"></div>
</body>
</html>
`;
}

const phead = ({ title, lead = '', crumb = '', color = 'grape', extra = '' }) =>
  `<div class="phead on-${color}">${BERRIES('crop')}${crumb ? `<p class="crumb">${crumb}</p>` : ''}<h1>${e(title)}</h1>${lead ? `<p class="lead">${lead}</p>` : ''}${extra}</div>`;
const codebox = (id, label, text, hint = '', attrs = '') =>
  `<div class="codebox"${attrs}><div class="codebox-head"><h3 id="${id}-h">${label}</h3><button class="btn btn-sm btn-gray" type="button" data-copy="#${id}" aria-describedby="${id}-h">Copy</button></div><pre id="${id}" tabindex="0"${attrs.includes('data-out') ? '' : ''}>${e(text)}</pre>${hint ? `<p class="hint">${hint}</p>` : ''}</div>`;
const outbox = (key, label, text, hint = '', extra = '', h = 4) =>
  `<div class="codebox"${extra}><div class="codebox-head"><h${h} id="out-${key}-h">${label}</h${h}><button class="btn btn-sm btn-gray" type="button" data-copy="#out-${key}" aria-describedby="out-${key}-h">Copy</button></div><pre id="out-${key}" data-out="${key}" tabindex="0" aria-labelledby="out-${key}-h">${e(text)}</pre>${hint ? `<p class="hint">${hint}</p>` : ''}</div>`;

function searchBox(id) { return `<div class="search" data-search role="search"><label class="sr-only" for="${id}">Search skills</label><input type="search" id="${id}" placeholder="Search ${SKILLS.length} skills: logo, invoice, blender, landing page…" autocomplete="off"><p class="search-status small muted" aria-live="polite"></p><ul class="results"></ul></div>`; }
function levelBadge(level) {
  if (!level) return '';
  const tip = { proven: 'Proven: method used on real paid work', starter: 'Starter: researched, not yet proven on a job', 'third-party': 'Third-party: bundled from another author under its licence' }[level];
  return `<li class="badge ${level}" title="${e(tip)}"><span class="sr-only">Level: </span>${e(level)}</li>`;
}
function badges(s, { works = true } = {}) {
  return `<ul class="badges">${levelBadge(s.level)}${s.version ? `<li class="badge"><span class="sr-only">Version </span>v${e(s.version)}</li>` : ''}${s.last_verified ? `<li class="badge">Verified ${e(s.last_verified)}</li>` : ''}</ul>${works ? `<p class="works">Works with ${WORKS.map(e).join(', ')}</p>` : ''}`;
}
const creditLine = (d) => (d.credit ? `<p class="credit">By ${e(d.credit.by)} (${e(d.credit.license)}). <a href="/domains/${d.slug}/notice/">Notice and licence</a></p>` : '');

/* ---------------- assets ---------------- */
fs.rmSync(OUT, { recursive: true, force: true });
fs.mkdirSync(OUT, { recursive: true });
{
  const css = read(path.join(HERE, 'assets/tokens.css')) + '\n' + read(path.join(HERE, 'assets/style.css')) + read(path.join(HERE, 'assets/hero.css'));
  fs.mkdirSync(path.join(OUT, 'assets'), { recursive: true });
  fs.copyFileSync(path.join(HERE, 'assets/dm-sans.woff2'), path.join(OUT, 'assets/dm-sans.woff2'));
  fs.copyFileSync(path.join(HERE, 'assets/og.png'), path.join(OUT, 'assets/og.png'));
  assetV.og = sha256(fs.readFileSync(path.join(HERE, 'assets/og.png'))).slice(0, 10);
  assetV.css = sha256(css).slice(0, 10);
  write('assets/site.css', css);
  const core = read(path.join(HERE, 'assets/install-core.mjs'));
  const coreV = sha256(core).slice(0, 10);
  write('assets/install-core.js', core);
  const js = read(path.join(HERE, 'assets/app.js')).replace("'./install-core.mjs'", `'./install-core.js?v=${coreV}'`);
  assetV.js = sha256(js).slice(0, 10);
  write('assets/app.js', js);
  write('favicon.svg', `<svg xmlns="http://www.w3.org/2000/svg" ${MARK.slice(5).replace(' aria-hidden="true" focusable="false"', '')}`);
}

/* ---------------- raw copies ---------------- */
for (const d of domains) {
  for (const f of d.extraFiles) fs.cpSync(path.join(domainsDir, d.slug, f), path.join(OUT, 'raw', d.slug, f));
  for (const s of d.skills) for (const f of s.files) fs.cpSync(path.join(s.dir, f.path), path.join(OUT, 'raw', s.domain, s.folder, f.path));
}

/* ---------------- picker ---------------- */
function bundleIds(b) {
  if (b.all) return SKILLS.map((s) => s.id);
  const ids = new Set();
  for (const d of domains) {
    if ((b.domains || []).includes(d.slug) || (b.match || []).some((re) => new RegExp(re).test(d.slug))) d.skills.forEach((s) => ids.add(s.id));
  }
  for (const id of b.skills || []) { const s = SKILLS.find((x) => x.id === id); if (s) ids.add(id); else warn(`Bundle ${b.id}: skill ${id} not found`); }
  for (const slug of b.domains || []) if (!domains.some((d) => d.slug === slug)) warn(`Bundle ${b.id}: domain ${slug} not found (skipped)`);
  return [...ids];
}
const BUNDLES = bundlesData.bundles.map((b) => ({ ...b, ids: bundleIds(b) }));

function picker({ fixed = null } = {}) {
  const agent = AGENTS[0];
  // On /install/ the picker sits right under the h1; on a skill page it sits under an h2.
  const H = fixed ? 3 : 2;
  const box = (key, label, text, hint = '', extra = '') => outbox(key, label, text, hint, extra, H + 1);
  const sel = fixed ? [fixed.id] : SKILLS.map((s) => s.id);
  const out = makeOutputs({ catalog: skillsJson, agent, scope: 'global', ref: 'main', selected: sel });
  const agentsSeg = `<fieldset><legend>Agent</legend><div class="seg">${AGENTS.map((a, i) => `<label><input type="radio" name="agent" value="${a.id}"${i === 0 ? ' checked' : ''}><span>${e(a.name)}</span></label>`).join('')}</div><div data-agent-note><p class="small">Installs to <code>${e(agent.global)}/</code> in your home folder.</p></div></fieldset>`;
  const scopeSeg = `<fieldset><legend>Scope</legend><div class="seg"><label><input type="radio" name="scope" value="global" checked><span>Global (user-level)</span></label><label><input type="radio" name="scope" value="project"><span>Project (this repo only)</span></label></div></fieldset>`;
  const refField = `<label class="field" for="ref">Version <input type="text" id="ref" value="main" autocomplete="off" spellcheck="false" aria-describedby="ref-hint"></label><p class="small muted" id="ref-hint">Use <code>main</code> for the latest, or a release tag${version ? ` such as <code>v${e(version)}</code>` : ''}. <span id="ref-error" role="status"></span></p>`;

  let tree = '';
  if (!fixed) {
    tree = `<fieldset><legend>Skills</legend>
<div class="bundle-pick" role="group" aria-label="Bundles">${BUNDLES.filter((b) => b.ids.length).map((b) => `<button type="button" class="btn btn-sm btn-gray" data-bundle="${b.id}" data-ids="${e(JSON.stringify(b.ids))}">${e(b.name)}</button>`).join('')}<button type="button" class="btn btn-sm btn-gray" data-clear>Clear</button></div>
<label class="field" for="tree-filter" style="margin-top:14px">Filter skills <input type="search" id="tree-filter" placeholder="e.g. landing page, blender, invoice" autocomplete="off"></label>
<p class="small muted" id="filter-status" aria-live="polite"></p>
<div class="tree"><div class="row"><label><input type="checkbox" id="pick-all" checked><span><strong>All skills</strong> <span class="count">(${SKILLS.length})</span></span></label></div>
<ul>${domains.filter((d) => d.skills.length).map((d) => `<li class="dom" data-text="${e(`${d.slug} ${d.title}`.toLowerCase())}"><div class="row"><button type="button" class="toggle" aria-expanded="false" aria-controls="kids-${d.slug}"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 3l5 5-5 5"/></svg><span class="sr-only">Show skills in ${e(d.title)}</span></button><label><input type="checkbox" data-domain="${d.slug}" checked><span>${e(d.title)}</span></label><span class="count" id="count-${d.slug}">${d.skills.length}/${d.skills.length}</span></div>
<ul class="kids" id="kids-${d.slug}" hidden>${d.skills.map((s) => `<li data-text="${e(`${s.name} ${s.title} ${clip(s.description, 160)}`.toLowerCase())}"><div class="row"><label><input type="checkbox" name="skill" value="${s.id}" data-skill="${d.slug}" checked><span>${e(s.title)} <span class="count">${e(s.name)}${s.level ? ` · ${e(s.level)}` : ''}</span></span></label></div></li>`).join('')}</ul></li>`).join('\n')}</ul></div>
</fieldset>`;
  }
  const summaryLine = `<p class="status" role="status">${sel.length} skill${sel.length === 1 ? '' : 's'} selected</p>`;
  return `<div id="picker" class="picker"${fixed ? ` data-fixed="${fixed.id}"` : ''}>
<div class="picker-controls">${fixed ? '' : summaryLine}${tree}${agentsSeg}${scopeSeg}${refField}</div>
<div class="outputs">
<h${H}>a) Copy-paste prompt</h${H}>
${box('prompt', 'Prompt for your agent', out.prompt, 'Paste it into your agent. It shows you every file and asks before writing anything.')}
<h${H}>b) One-line command</h${H}>
${box('sh', 'macOS / Linux (curl + tar)', out.sh, 'Run it in a terminal' + ' (for project scope, from the repository root). <code>tar -k</code> keeps files you already have; delete an old skill folder first to update it.')}
${box('ps', 'Windows (PowerShell)', out.ps, 'Uses the <code>tar</code> built into Windows 10 and later.')}
${box('verify', 'Optional: check the sha256 of every installed file', '', 'Every line should end in <code>OK</code>. Needs JavaScript to fill in the checksums.', ' data-verify-box')}
<h${H}>c) Zip download</h${H}>
<div class="codebox"><ul class="ziplist" data-zips>${out.zips.map((z) => `<li><a href="${z.url}">${e(z.name)}.zip</a></li>`).join('')}</ul><p class="hint">From the latest GitHub release. Each zip holds the skill folders of a domain: unzip them into your skills folder.</p></div>
<h${H}>d) Claude Code plugin</h${H}>
${box('plugin', 'Type these in Claude Code', out.plugin.join('\n'), 'The plugin installs whole domains (or <code>all</code>). Claude Code only.')}
<h${H}>Manage installed skills</h${H}>
<details><summary>Update prompt</summary>${box('update', 'Update', out.update)}</details>
<details><summary>List installed prompt</summary>${box('list', 'List installed', out.list)}</details>
<details><summary>Uninstall prompt</summary>${box('uninstall', 'Uninstall', out.uninstall)}</details>
</div></div>
<script type="application/json" id="agents-data">${JSON.stringify({ agents: AGENTS }).replace(/</g, '\\u003c')}</script>`;
}

/* ---------------- pages: skill ---------------- */
const issueUrl = (s) => {
  const body = [`**Skill:** ${s.id} (v${s.version || '?'})`, '**Agent:** ', '**Output level:** quick / standard / detailed / expert', '', '**Did it work?** yes / partly / no', '', '**What happened:**', '', '**What would make it better:**', '', '<!-- No personal or client data, please. -->'].join('\n');
  return `${GH}/issues/new?${new URLSearchParams({ title: `Feedback: ${s.name}`, body, labels: 'feedback' })}`;
};

function rewriter(s, baseRel = '') {
  // Relative links in a skill: references/*.md -> reference pages; other files -> raw copies; outside the folder -> GitHub.
  const refFiles = new Set(s.files.map((f) => f.path));
  return {
    resolveHref(href) {
      if (/^([a-z][a-z0-9+.-]*:|#|\/)/i.test(href)) return href;
      const [p, hash = ''] = href.split('#');
      const target = posix(path.posix.normalize(path.posix.join(baseRel, p)));
      if (target.startsWith('..')) return url.ghBlob(posix(path.posix.normalize(`${s.path}/${target}`))) + (hash ? `#${hash}` : '');
      if (refFiles.has(target)) return (/^references\/.*\.md$/.test(target) ? url.ref(s, target) : target === 'SKILL.md' ? url.skill(s) : url.raw(s, target)) + (hash ? `#${hash}` : '');
      return url.ghBlob(`${s.path}/${target}`);
    },
    codeLink(text) {
      const t = text.replace(/^\.\//, '');
      if (!refFiles.has(t) || t === 'SKILL.md') return null;
      return /^references\/.*\.md$/.test(t) ? url.ref(s, t) : url.raw(s, t);
    },
  };
}

for (const d of domains) {
  for (const s of d.skills) {
    const r = render(s.body, { dropTitle: true, ...rewriter(s) });
    const toc = r.headings.filter((h) => h.level === 2);
    const refs = s.files.filter((f) => f.path.startsWith('references/'));
    const others = s.files.filter((f) => !f.path.startsWith('references/') && f.path !== 'SKILL.md');
    const rawAbs = SITE + url.raw(s);
    const chat = `Read ${rawAbs} and follow this skill for my task: `;
    const lead = e(clip(s.description.replace(/`/g, ''), 420));
    const crumb = `<a href="/domains/">Domains</a> › <a href="${url.domain(d.slug)}">${e(d.title)}</a>`;
    const extra = `${badges(s, { works: false })}${d.credit ? `<p class="credit" style="color:inherit">By ${e(d.credit.by)} (${e(d.credit.license)}). <a href="/domains/${d.slug}/notice/">Notice and licence</a></p>` : ''}`;
    const body = `${phead({ title: s.title, lead, crumb, color: d.color, extra })}
<div class="actions no-print">
<a class="btn btn-filled" href="#install">Install this skill</a>
<button class="btn btn-gray" type="button" data-copy="#raw-src">Copy raw</button>
<button class="btn btn-gray" type="button" data-copy="${e(chat)}">Use in chat</button>
<a class="btn btn-gray" href="${url.raw(s)}">Open raw</a>
<a class="btn btn-gray" href="${e(issueUrl(s))}">Did this work?</a>
</div>
<p class="works">Skill name <code>${e(s.name)}</code> · Works with ${WORKS.map(e).join(', ')}${s.compatibility ? ` · ${e(s.compatibility)}` : ''}</p>
<div class="layout" style="margin-top:28px">
<article class="prose">${r.html}</article>
<aside class="aside" aria-label="About this skill">
${toc.length ? `<nav class="panel toc" aria-label="On this page"><h2>On this page</h2><ul>${toc.map((h) => `<li><a href="#${h.id}">${e(h.text)}</a></li>`).join('')}</ul></nav>` : ''}
<section class="panel"><h2>References</h2>${refs.length ? `<ul>${refs.map((f) => `<li><a href="${f.path.endsWith('.md') ? url.ref(s, f.path) : url.raw(s, f.path)}">${e(f.path.replace(/^references\//, ''))}</a></li>`).join('')}</ul><p class="small muted">Loaded by the agent only when a step needs them.</p>` : '<p class="small muted">No reference files.</p>'}</section>
${others.length ? `<section class="panel"><h2>Other files</h2><ul>${others.map((f) => `<li><a href="${url.raw(s, f.path)}">${e(f.path)}</a></li>`).join('')}</ul></section>` : ''}
<section class="panel"><h2>Source</h2><ul><li><a href="${url.ghTree(s.path)}">View on GitHub</a></li><li><a href="${url.domain(d.slug)}">More ${e(d.title)} skills</a></li>${d.cheat ? `<li><a href="${url.cheat(d.slug)}">${e(d.title)} cheatsheet</a></li>` : ''}</ul><p class="small muted">sha256 <code>${s.sha256.slice(0, 16)}…</code> (${s.files.length} files)</p></section>
</aside>
</div>
<section class="block no-print" aria-labelledby="install"><h2 id="install">Install this skill</h2><p class="lead">Pick your agent and scope. Want more? <a href="/install/?skills=${encodeURIComponent(s.id)}">Open the full installer</a>.</p>
${picker({ fixed: s })}
</section>
<textarea id="raw-src" hidden readonly aria-hidden="true">${e(s.raw)}</textarea>`;
    page(url.skill(s), layout({ title: `${s.title} (${d.title})`, description: s.description, path: url.skill(s), body, nav: '/domains/' }));

    for (const f of refs.filter((x) => x.path.endsWith('.md'))) {
      const md = read(path.join(s.dir, f.path));
      const rr = render(splitFrontmatter(md).body, { dropTitle: true, ...rewriter(s, path.posix.dirname(f.path)) });
      const rt = rr.title || f.path.replace(/^references\//, '');
      const rb = `${phead({ title: rt, crumb: `<a href="/domains/">Domains</a> › <a href="${url.domain(d.slug)}">${e(d.title)}</a> › <a href="${url.skill(s)}">${e(s.title)}</a>`, color: d.color, lead: `Reference for the <code>${e(s.name)}</code> skill: <code>${e(f.path)}</code>` })}
<div class="actions no-print"><a class="btn btn-gray" href="${url.skill(s)}">Back to the skill</a><a class="btn btn-gray" href="${url.raw(s, f.path)}">Open raw</a></div>
<div class="layout narrow" style="margin-top:24px"><article class="prose">${rr.html}</article></div>`;
      page(url.ref(s, f.path), layout({ title: `${rt} · ${s.title}`, description: `Reference for ${s.title}`, path: url.ref(s, f.path), body: rb, nav: '/domains/' }));
    }
  }
}

/* ---------------- pages: domains ---------------- */
function skillCard(s, d) {
  return `<li class="card"><h3><a class="stretch" href="${url.skill(s)}">${e(s.title)}</a></h3><p><code>${e(s.name)}</code></p><p style="margin-top:8px">${e(clip(s.description.replace(/`/g, ''), 220))}</p>${badges(s)}${d.credit ? `<p class="credit below">By ${e(d.credit.by)} (${e(d.credit.license)})</p>` : ''}</li>`;
}
function domainOverview(d) {
  if (!d.readme) return d.skills.length ? '' : '<p>Skills for this domain are on the way.</p>';
  const names = new Set(d.skills.map((s) => s.name));
  const lines = d.readme.replace(/^#\s+.+$/m, '').split('\n');
  const kept = lines.filter((l) => { const m = /^\s*[-*]\s+\*\*([a-z0-9-]+)\*\*/.exec(l); return !(m && names.has(m[1])); });
  let md = kept.join('\n').replace(/^(#+\s*)?skills:?\s*$/gim, '').trim();
  // The page head already shows the first paragraph.
  const [first, ...rest] = md.split(/\n\s*\n/);
  if (d.summary && firstParagraph(first) === d.summary) md = rest.join('\n\n').trim();
  if (!md) return '';
  return render(md, { shiftHeadings: 1, resolveHref: (h) => (/^([a-z][a-z0-9+.-]*:|#|\/)/i.test(h) ? h : h === 'NOTICE.md' ? `/domains/${d.slug}/notice/` : url.ghBlob(`domains/${d.slug}/${h}`)), codeLink: (t) => (t === 'NOTICE.md' && d.notice ? `/domains/${d.slug}/notice/` : null) }).html;
}
for (const d of domains) {
  const overview = domainOverview(d);
  const counts = ['proven', 'starter', 'third-party'].map((l) => [l, d.skills.filter((s) => s.level === l).length]).filter(([, n]) => n);
  const body = `${phead({ title: d.title, crumb: '<a href="/domains/">Domains</a>', color: d.color, lead: e(d.summary || `${d.skills.length} skills`), extra: `<ul class="badges"><li class="badge">${d.skills.length} skill${d.skills.length === 1 ? '' : 's'}</li>${counts.map(([l, n]) => `<li class="badge">${n} ${l}</li>`).join('')}</ul>${d.credit ? `<p class="credit" style="color:inherit">By ${e(d.credit.by)} (${e(d.credit.license)}). <a href="/domains/${d.slug}/notice/">Notice and licence</a></p>` : ''}` })}
<div class="actions">${d.skills.length ? `<a class="btn btn-filled" href="/install/?skills=${encodeURIComponent(`${d.slug}/*`)}">Install this domain</a>` : ''}${d.cheat ? `<a class="btn btn-gray" href="${url.cheat(d.slug)}">Printable cheatsheet</a>` : ''}${d.readme ? `<a class="btn btn-gray" href="/raw/${d.slug}/README.md">Raw README</a>` : ''}</div>
${overview ? `<div class="layout narrow" style="margin-top:20px"><div class="prose">${overview}</div></div>` : ''}
<section class="block" aria-labelledby="skills-h"><h2 id="skills-h">Skills</h2>
${d.skills.length ? `<ul class="grid" style="list-style:none;padding:0;margin:0">${d.skills.map((s) => skillCard(s, d)).join('\n')}</ul>` : '<p>No skills yet.</p>'}
</section>`;
  page(url.domain(d.slug), layout({ title: d.title, description: d.summary || `${d.title} skills for AI agents`, path: url.domain(d.slug), body, nav: '/domains/' }));
  if (d.notice) {
    const nb = `${phead({ title: `${d.title}: notice`, crumb: `<a href="/domains/">Domains</a> › <a href="${url.domain(d.slug)}">${e(d.title)}</a>`, color: d.color })}
<div class="layout narrow"><article class="prose">${render(splitFrontmatter(d.notice).body, { dropTitle: true, resolveHref: (h) => (/^([a-z]+:|#|\/)/i.test(h) ? h : `/raw/${d.slug}/${h}`), codeLink: (t) => (d.extraFiles.includes(t) ? `/raw/${d.slug}/${t}` : null) }).html}
${d.credit?.licenseFile ? `<p><a href="/raw/${d.slug}/${d.credit.licenseFile}">Full licence text (${e(d.credit.licenseFile)})</a></p>` : ''}${d.credit?.source ? `<p>Original source: <a href="${e(d.credit.source)}">${e(d.credit.source)}</a></p>` : ''}</article></div>`;
    page(`/domains/${d.slug}/notice/`, layout({ title: `${d.title} notice`, description: `Credit and licence for ${d.title}`, path: `/domains/${d.slug}/notice/`, body: nb, nav: '/domains/' }));
  }
}
const domainCard = (d) => `<li class="card"><div class="tile t-${d.color}" aria-hidden="true">${e(d.title.replace(/[^A-Za-z0-9]/g, '').slice(0, 2))}</div><h3><a class="stretch" href="${url.domain(d.slug)}">${e(d.title)}</a></h3><p>${e(clip(d.summary || '', 160))}</p><p class="meta">${d.skills.length} skill${d.skills.length === 1 ? '' : 's'}${d.credit ? ` · by ${e(d.credit.by)}` : ''}</p></li>`;
const domainGrid = () => `<ul class="grid" style="list-style:none;padding:0;margin:0">${domains.map(domainCard).join('\n')}</ul>`;

page('/domains/', layout({ title: 'Domains', description: 'Every Fruit Labs Skills domain.', path: '/domains/', nav: '/domains/', body: `${phead({ title: 'Domains', lead: `${SKILLS.length} skills in ${domains.length} domains, grouped by profession.` })}${searchBox('q-domains')}<h2 class="sr-only">All domains</h2><div style="margin-top:24px">${domainGrid()}</div>` }));

/* ---------------- install page ---------------- */
{
  const agentRows = AGENTS.map((a) => `<tr><th scope="row">${e(a.name)}</th><td><code>${e(a.global)}</code></td><td><code>${e(a.project)}</code></td><td>${e(a.status)}</td><td>${a.sources.map((u, i) => `<a href="${e(u)}">source${a.sources.length > 1 ? ` ${i + 1}` : ''}</a>`).join(', ')}</td></tr>`).join('');
  const body = `${phead({ title: 'Install skills', lead: 'Pick all skills, whole domains or single skills. Pick your agent and scope. Copy one prompt or one command. Done in a minute.', color: 'grape' })}
${picker()}
<section class="block" aria-labelledby="folders"><h2 id="folders">Where each agent looks</h2><p class="lead">Checked on each vendor's docs on ${e(agentsData.checked)}. "Other" uses the shared <code>~/.agents/skills</code> folder.</p>
<div class="tablewrap"><table><thead><tr><th scope="col">Agent</th><th scope="col">Global</th><th scope="col">Project</th><th scope="col">Status</th><th scope="col">Docs</th></tr></thead><tbody>${agentRows}</tbody></table></div>
<p class="small muted">Full details, including other folders each agent reads, are in <a href="/data/agents.json">agents.json</a>.</p></section>`;
  page('/install/', layout({ title: 'Install', description: 'Install Fruit Labs Skills into Claude Code, Codex, Cursor, Gemini CLI, OpenCode, GitHub Copilot or any agent.', path: '/install/', body, nav: '/install/' }));
  write('data/agents.json', JSON.stringify(agentsData, null, 2));
}

/* ---------------- home ---------------- */
{
  const ICONS = {
    layers: '<path d="M12 3 2 8l10 5 10-5-10-5Z"/><path d="m2 13 10 5 10-5"/>',
    ask: '<circle cx="12" cy="12" r="9.5"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6"/><path d="M12 17.5h.01"/>',
    levels: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    check: '<path d="m4 12.5 5 5L20 6.5"/>',
  };
  const icon = (k) => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICONS[k]}</svg>`;
  const feature = (k, color, h, p) => `<li class="card"><div class="tile t-${color}">${icon(k)}</div><h3>${h}</h3><p>${p}</p></li>`;
  const allPlugin = [`/plugin marketplace add ${REPO}`, '/plugin install all@fruit-labs-skills'].join('\n');
  const levelCount = (l) => SKILLS.filter((s) => s.level === l).length;
  const body = `<section class="hero skills-hero">
<h1>Give your AI expert skills</h1>
<div class="hero-row"><p class="lead">A skill teaches your AI how a professional does the job: what to ask, what to do and what to check. ${SKILLS.length} skills in ${domains.length} fields, free and open source.</p>
<div class="actions"><a class="btn btn-filled btn-lg" href="/install/">Install in 1 minute</a><a class="btn btn-gray btn-lg" href="/domains/">Browse the skills</a></div></div>
${heroScene()}
</section>
<ol class="stands" id="steps" aria-label="Install in 1 minute">
<li class="stand on-cherry">${BERRIES('crop')}<h2>1. Pick</h2><p>All skills, a bundle, whole domains or single skills. Then your agent, and global or project.</p><div class="step-end"><a class="btn btn-lg btn-white" href="/install/">Open the installer</a></div></li>
<li class="stand on-tangerine">${BERRIES('crop')}<h2>2. Copy</h2><p>One prompt for your agent, or a one-line command for your terminal.</p><div class="step-end"><div class="step-ui"><p>Install the Fruit Labs skills I picked. Show me the files and ask before writing.</p></div></div></li>
<li class="stand on-grape">${BERRIES('crop')}<h2>3. Paste</h2><p>Your agent checks every file and asks before it writes anything.</p><div class="step-end"><div class="step-ui"><p class="ui-title">Installing skills <span>2 of 3</span></p><ul class="ui-list"><li><i class="sdot dot-kiwi"></i>Show the file list</li><li><i class="sdot dot-kiwi"></i>Check every checksum</li><li><i class="sdot dot-blueberry"></i>Ask before writing</li></ul></div></div></li>
</ol>
<section class="block" aria-labelledby="what"><h2 id="what">What a skill is</h2><p class="lead">A folder of expert know-how that any agent reads only when your task needs it. <a href="/guides/what-are-skills/">Learn more</a>.</p>
<ul class="grid features" style="list-style:none;padding:0;margin:0">
${feature('layers', 'grape', 'Progressive loading saves tokens', 'The agent sees one short description per skill. It opens the full method, and its references, only when a task matches.')}
${feature('ask', 'cherry', 'Intake questions', 'Only the questions that change the result, each with a recommended default. Say "you decide" and it goes.')}
${feature('levels', 'tangerine', 'Output levels', '<code>quick</code>, <code>standard</code>, <code>detailed</code> or <code>expert</code>, for a beginner, pro or client-ready audience.')}
${feature('check', 'kiwi', 'Testing built in', 'A quality bar mapped to real standards, and a "verify before done" step the agent must run and show you.')}
</ul></section>
<section class="block" aria-labelledby="claude-code"><h2 id="claude-code">Using Claude Code?</h2><p class="lead">Install everything as a plugin. It also works with Codex, Cursor, Gemini CLI, OpenCode, GitHub Copilot and any agent that reads <code>SKILL.md</code>.</p>
${codebox('home-plugin', 'Paste into Claude Code', allPlugin, 'Or install one domain: <code>/plugin install &lt;domain&gt;@fruit-labs-skills</code>.')}
<div class="actions"><a class="btn btn-filled" href="/install/">Open the installer</a><a class="btn btn-gray" href="/guides/installing/">Global or project?</a></div>
</section>
<section class="block" aria-labelledby="domains-h"><div class="block-head"><div><h2 id="domains-h">Domains</h2><p class="lead">Grouped by profession, ${domains.every((d) => d.cheat) ? 'each' : 'almost all'} with a printable cheatsheet.</p></div></div>
${searchBox('q-home')}<div style="margin-top:20px">${domainGrid()}</div></section>
<section class="block" aria-labelledby="bundles-h"><h2 id="bundles-h">Bundles</h2><p class="lead">Ready-made sets for common kinds of work. Open one in the installer and adjust.</p>
<ul class="grid" style="list-style:none;padding:0;margin:0">${BUNDLES.map((b) => `<li class="card"><div class="tile t-${b.color || 'grape'}" aria-hidden="true">${b.ids.length}</div><h3><a class="stretch" href="/install/?bundle=${b.id}">${e(b.name)}</a></h3><p>${e(b.blurb || '')}</p><p class="meta">${b.ids.length} skill${b.ids.length === 1 ? '' : 's'}</p></li>`).join('')}</ul></section>
<section class="cta on-grape">${BERRIES('crop')}<h2>Try it on your next task.</h2><p>One prompt is all it takes to start.</p><a class="btn btn-lg btn-white" href="/install/">Install in 1 minute</a></section>`;
  page('/', layout({ title: 'Home', path: '/', body, bodyClass: 'home' }));
}

/* ---------------- guides ---------------- */
const guideDir = path.join(HERE, 'content/guides');
const guides = fs.readdirSync(guideDir).filter((f) => f.endsWith('.md')).sort().map((f) => {
  const fm = splitFrontmatter(read(path.join(guideDir, f)));
  return { slug: f.replace(/^\d+-/, '').replace(/\.md$/, ''), title: fm.data.title || f, description: fm.data.description || '', body: fm.body };
});
const authoringSkill = SKILLS.find((s) => /skill.*(author|writ|creat)|(author|writ|creat).*skill/.test(s.name));
const agentsTableMd = ['| Agent | Global | Project | Also reads | Status | Docs |', '|---|---|---|---|---|---|',
  ...AGENTS.map((a) => `| ${a.name} | \`${a.global}\` | \`${a.project}\` | ${a.alsoReads.join('; ').replace(/\|/g, '\\|') || '–'} | ${a.status} | ${a.sources.map((u, i) => `[${i + 1}](${u})`).join(' ')} |`)].join('\n') +
  `\n\nStatus: **verified** = read on the vendor's own docs on ${agentsData.checked}; **caveat** = see the note; **generic** = the shared convention for agents not listed.\n\n` +
  AGENTS.filter((a) => a.notes).map((a) => `- **${a.name}:** ${a.notes}`).join('\n');
const guideNav = (cur) => `<nav class="panel toc" aria-label="Guides"><h2>Guides</h2><ul>${guides.map((g) => `<li><a href="/guides/${g.slug}/"${g.slug === cur ? ' aria-current="page"' : ''}>${e(g.title)}</a></li>`).join('')}<li><a href="/guides/templates/"${cur === 'templates' ? ' aria-current="page"' : ''}>Project templates</a></li></ul></nav>`;
for (const g of guides) {
  const md = g.body.replace('{{agents-table}}', agentsTableMd).replace('{{skill-authoring}}', authoringSkill
    ? `install the [${authoringSkill.title}](${url.skill(authoringSkill)}) skill and say "write a skill for <your method>".`
    : `install the [fruit-labs](/install/?skills=agentic/fruit-labs) router skill and ask it to "write a new skill following AUTHORING.md".`);
  const r = render(md, { dropTitle: true });
  const body = `${phead({ title: r.title || g.title, lead: e(g.description), crumb: '<a href="/guides/">Guides</a>', color: 'grape' })}<div class="layout"><article class="prose">${r.html}</article><aside class="aside">${guideNav(g.slug)}</aside></div>`;
  page(`/guides/${g.slug}/`, layout({ title: g.title, description: g.description, path: `/guides/${g.slug}/`, body, nav: '/guides/' }));
}
// Templates
const tplDir = path.join(ROOT, 'templates');
const templates = isDir(tplDir) ? fs.readdirSync(tplDir).filter((t) => !t.startsWith('.') && isDir(path.join(tplDir, t))).sort().map((name) => {
  const dir = path.join(tplDir, name);
  const readme = exists(path.join(dir, 'README.md')) ? splitFrontmatter(read(path.join(dir, 'README.md'))).body : '';
  const h1 = /^#\s+(.+)$/m.exec(readme);
  return { name, title: h1 ? plainText(h1[1]) : titleCase(name), summary: readme ? firstParagraph(readme.replace(/^#\s+.+$/m, '')) : '', files: walk(dir) };
}) : [];
{
  const top = 'fruit-labs-skills-main';
  const archive = `https://codeload.github.com/${REPO}/tar.gz/refs/heads/${BRANCH}`;
  const items = templates.map((t) => {
    const prompt = [`Set up a new project from the Fruit Labs "${t.name}" template.`, '', `1. Ask me for the project folder name and where to create it. Don't use a folder that already has files without asking.`, `2. In a new temporary folder, download ${archive} and extract only ${top}/templates/${t.name}/.`, '3. Show me the files you will create and ask before writing.', '4. Copy them (including dotfolders such as .claude/) into the project folder. Never overwrite an existing file without asking.', '5. Delete only the temporary folder. Then read the template README.md and walk me through its "Start a project" steps.'].join('\n');
    const sh = `mkdir -p <project> && curl -fsSL ${archive} | tar -xzkf - -C <project> --strip-components=3 '${top}/templates/${t.name}'`;
    return `<section class="card" style="margin-bottom:20px" aria-labelledby="tpl-${t.name}"><h2 id="tpl-${t.name}" style="margin:0 0 6px">${e(t.title)}</h2><p><code>templates/${e(t.name)}</code>${t.summary ? ` · ${e(t.summary)}` : ''}</p>
<details style="margin:12px 0"><summary>${t.files.length} files</summary><ul class="small">${t.files.map((f) => `<li><code>${e(f)}</code></li>`).join('')}</ul></details>
${codebox(`tpl-${t.name}-prompt`, 'Copy-paste prompt', prompt)}${codebox(`tpl-${t.name}-sh`, 'macOS / Linux', sh, 'Replace <code>&lt;project&gt;</code> with your folder name.')}
<p><a href="${url.ghTree(`templates/${t.name}`)}">View on GitHub</a></p></section>`;
  }).join('\n');
  const body = `${phead({ title: 'Project templates', lead: 'Starter folders with AGENTS.md, MEMORY.md and the skills to install, so any agent can pick up the project.', crumb: '<a href="/guides/">Guides</a>', color: 'tangerine' })}<div class="layout"><div>${items || '<p>No templates yet.</p>'}</div><aside class="aside">${guideNav('templates')}</aside></div>`;
  page('/guides/templates/', layout({ title: 'Project templates', description: 'Project templates for agent-run work.', path: '/guides/templates/', body, nav: '/guides/' }));
  page('/templates/', `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Templates</title><meta http-equiv="refresh" content="0; url=/guides/templates/"><link rel="canonical" href="${SITE}/guides/templates/"></head><body><p><a href="/guides/templates/">Project templates</a></p></body></html>`, { sitemap: false });
}
page('/guides/', layout({ title: 'Guides', description: 'Learn what skills are, how to install them and how to get the most out of them.', path: '/guides/', nav: '/guides/', body: `${phead({ title: 'Guides', lead: 'What skills are, how to install them, and how to get senior-level work out of any agent.' })}<h2 class="sr-only">All guides</h2><ul class="grid" style="list-style:none;padding:0;margin:0">${[...guides.map((g) => ({ href: `/guides/${g.slug}/`, title: g.title, d: g.description })), { href: '/guides/templates/', title: 'Project templates', d: `${templates.length} starter folders with download and copy prompts.` }].map((g, i) => `<li class="card"><div class="tile t-${COLORS[i % COLORS.length]}" aria-hidden="true">${i + 1}</div><h3><a class="stretch" href="${g.href}">${e(g.title)}</a></h3><p>${e(g.d)}</p></li>`).join('')}</ul>` }));

/* ---------------- cheatsheets ---------------- */
for (const d of domains.filter((x) => x.cheat)) {
  const r = render(splitFrontmatter(d.cheat).body, { resolveHref: (h) => (/^([a-z]+:|#|\/)/i.test(h) ? h : url.ghBlob(`domains/${d.slug}/${h}`)) });
  const body = `${phead({ title: `${d.title} cheatsheet`, crumb: '<a href="/cheatsheets/">Cheatsheets</a>', color: d.color, lead: `The ${d.title.toLowerCase()} rules and commands that matter most, on one page.` })}
<div class="actions no-print" style="margin-bottom:20px"><button class="btn btn-filled" type="button" data-print>Print / Save as PDF</button><a class="btn btn-gray" href="${url.domain(d.slug)}">${e(d.title)} skills</a><a class="btn btn-gray" href="/raw/${d.slug}/CHEATSHEET.md">Raw Markdown</a></div>
<div class="sheet"><div class="prose">${r.html.replace(/<h1( [^>]*)?>([\s\S]*?)<\/h1>/, '<p class="sheet-title">$2</p>')}</div><p class="sheet-foot">Fruit Labs Skills · ${SITE.replace('https://', '')}${url.cheat(d.slug)} · MIT</p></div>`;
  page(url.cheat(d.slug), layout({ title: `${d.title} cheatsheet`, description: `Printable ${d.title} cheatsheet.`, path: url.cheat(d.slug), body, nav: '/cheatsheets/' }));
}
{
  const withSheet = domains.filter((d) => d.cheat);
  const without = domains.filter((d) => !d.cheat);
  const body = `${phead({ title: 'Cheatsheets', lead: 'One printable A4 page per domain: the rules and commands that matter most.', color: 'cherry' })}
${withSheet.length ? `<h2 class="sr-only">All cheatsheets</h2><ul class="grid" style="list-style:none;padding:0;margin:0">${withSheet.map((d) => `<li class="card"><div class="tile t-${d.color}" aria-hidden="true">${e(d.title.replace(/[^A-Za-z0-9]/g, '').slice(0, 2))}</div><h3><a class="stretch" href="${url.cheat(d.slug)}">${e(d.title)}</a></h3><p>${e(clip(d.summary, 140))}</p></li>`).join('')}</ul>` : '<p>No cheatsheets yet.</p>'}
${without.length ? `<p class="muted" style="margin-top:24px">Coming soon: ${without.map((d) => e(d.title)).join(', ')}.</p>` : ''}`;
  page('/cheatsheets/', layout({ title: 'Cheatsheets', description: 'Printable cheatsheets per domain.', path: '/cheatsheets/', body, nav: '/cheatsheets/' }));
}

/* ---------------- changelog + RSS ---------------- */
{
  const cl = exists(path.join(ROOT, 'CHANGELOG.md')) ? read(path.join(ROOT, 'CHANGELOG.md')) : '';
  const r = cl ? render(cl, { dropTitle: true, resolveHref: (h) => (/^([a-z]+:|#|\/)/i.test(h) ? h : url.ghBlob(h)) }) : { html: '<p>No changes recorded yet.</p>', headings: [] };
  const entries = [];
  const json = []; // the same entries as plain text, in the shape every Fruit Labs product publishes
  if (cl) {
    const parts = cl.split(/^## +/m).slice(1);
    const h2s = r.headings.filter((h) => h.level === 2);
    parts.forEach((part, i) => {
      const [head, ...rest] = part.split('\n');
      const date = isoDate((/(\d{4}-\d{2}-\d{2})/.exec(head) || [])[1]);
      const lines = rest.join('\n').split('\n').reduce((a, l) => { const m = /^[-*]\s+(.*)/.exec(l); if (m) a.push(m[1]); else if (l.trim() && !/^#/.test(l)) a.length ? (a[a.length - 1] += ` ${l.trim().replace(/^[-*]\s+/, '')}`) : a.push(l.trim()); return a; }, []);
      const label = head.replace(/[[\]]/g, '').trim().split(/\s/)[0];
      json.push({ version: /^v?\d/.test(label) ? label.replace(/^v/, '') : label, date, changes: lines.map((l) => plainText(l)) });
      entries.push({ title: plainText(head.trim()), date, id: h2s[i]?.id || '', html: render(rest.join('\n')).html });
    });
  }
  const body = `${phead({ title: 'Changelog', lead: 'What changed in the skills and on this site. <a href="/feed.xml">Subscribe with RSS</a>.', color: 'kiwi' })}<div class="layout narrow"><article class="prose">${r.html}</article></div>`;
  page('/changelog/', layout({ title: 'Changelog', description: 'Fruit Labs Skills changelog.', path: '/changelog/', body }));
  write('changelog.json', `${JSON.stringify({ product: 'Fruit Skills', version: json.find((x) => /^\d/.test(x.version))?.version || version, updated: json.map((x) => x.date).filter(Boolean).sort().pop() || null, entries: json }, null, 2)}\n`);
  const rfc822 = (d) => new Date(`${d || new Date().toISOString().slice(0, 10)}T00:00:00Z`).toUTCString();
  const items = entries.map((en) => `  <item>\n    <title>${e(en.title)}</title>\n    <link>${SITE}/changelog/#${en.id}</link>\n    <guid isPermaLink="false">fruit-labs-skills-${e(en.title)}</guid>\n    ${en.date ? `<pubDate>${rfc822(en.date)}</pubDate>\n    ` : ''}<description>${e(en.html)}</description>\n  </item>`).join('\n');
  write('feed.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n<channel>\n  <title>Fruit Labs Skills changelog</title>\n  <link>${SITE}/changelog/</link>\n  <atom:link href="${SITE}/feed.xml" rel="self" type="application/rss+xml"/>\n  <description>New and updated expert skills for AI agents.</description>\n  <language>en</language>\n  <lastBuildDate>${new Date().toUTCString()}</lastBuildDate>\n${items}\n</channel>\n</rss>\n`);
}

/* ---------------- 404 ---------------- */
page('/404.html', layout({ title: 'Page not found', path: '/404.html', body: `${phead({ title: 'Page not found', lead: 'That page doesn’t exist, or it moved. Try a search, or start from the home page.', color: 'cherry' })}${searchBox('q-404')}<p style="margin-top:20px"><a class="btn btn-gray" href="/">Home</a> <a class="btn btn-gray" href="/domains/">All domains</a></p>` }), { sitemap: false });

/* ---------------- machine-readable ---------------- */
write('skills.json', JSON.stringify(skillsJson, null, 2));
{
  const L = [`# Fruit Labs Skills`, '', `> Expert skills for AI agents in every field, learned from real-time work: ${SKILLS.length} skills in ${domains.length} domains. Each skill is a SKILL.md (Agent Skills format) with intake questions, output levels (quick, standard, detailed, expert), a workflow, a quality bar and a verify step. MIT licensed.`, '',
    `Install any skill: ${SITE}/install/ . Catalog with versions and sha256: ${SITE}/skills.json . To use a skill in chat, read its SKILL.md link below and follow it.`, ''];
  for (const d of domains.filter((x) => x.skills.length)) {
    L.push(`## ${d.title}`, '');
    if (d.summary) L.push(clip(d.summary, 300), '');
    for (const s of d.skills) L.push(`- [${s.name}](${SITE}${url.raw(s)})${s.description ? `: ${clip(s.description, 300)}` : ''}${s.level ? ` (${s.level})` : ''}`);
    L.push('');
  }
  L.push('## Optional', '', `- [All skills in one file](${SITE}/llms-full.txt): every SKILL.md, concatenated`, ...guides.map((g) => `- [${g.title}](${SITE}/guides/${g.slug}/): ${g.description}`), `- [Changelog](${SITE}/changelog/)`, '');
  write('llms.txt', L.join('\n'));
  const F = [`# Fruit Labs Skills: full text`, '', `> Every SKILL.md in the library (${SKILLS.length} skills). Reference files are not included; each skill links to them under ${SITE}/raw/<domain>/<skill>/references/.`, ''];
  for (const s of SKILLS) F.push('---', '', `# ${s.id}`, '', `Source: ${SITE}${url.raw(s)}`, '', s.raw.trim(), '');
  write('llms-full.txt', F.join('\n'));
}
write('robots.txt', `User-agent: *\nAllow: /\n\nSitemap: ${SITE}/sitemap.xml\n`);
write('sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${pages.map((p) => `  <url><loc>${SITE}${p}</loc></url>`).join('\n')}\n</urlset>\n`);
write('_headers', `/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: DENY
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Content-Security-Policy: default-src 'self'; script-src 'self' 'sha256-${THEME_HASH}' https://static.cloudflareinsights.com; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self' https://cloudflareinsights.com; base-uri 'self'; form-action 'self'; frame-ancestors 'none'
/assets/*
  Cache-Control: public, max-age=31536000, immutable
/*.md
  ! Content-Type
  Content-Type: text/markdown; charset=utf-8
/*.txt
  ! Content-Type
  Content-Type: text/plain; charset=utf-8
${['py', 'sh', 'ts', 'js', 'mjs', 'csv', 'yml', 'toml', 'srt', 'mmd', 'feature', 'jsonl'].map((x) => `/raw/*.${x}\n  ! Content-Type\n  Content-Type: text/plain; charset=utf-8`).join('\n')}
/raw/*
  Access-Control-Allow-Origin: *
  Content-Security-Policy: sandbox; default-src 'none'; img-src 'self' data:; style-src 'unsafe-inline'
/skills.json
  Access-Control-Allow-Origin: *
/changelog.json
  Access-Control-Allow-Origin: *
/llms.txt
  Access-Control-Allow-Origin: *
/llms-full.txt
  Access-Control-Allow-Origin: *
`);

/* ---------------- report ---------------- */
const size = walk(OUT).reduce((n, f) => n + fs.statSync(path.join(OUT, f)).size, 0);
console.log(`Built ${pages.length} pages, ${SKILLS.length} skills in ${domains.length} domains -> ${path.relative(process.cwd(), OUT) || OUT} (${(size / 1024 / 1024).toFixed(1)} MB) in ${Date.now() - t0} ms`);
if (warnings.length) {
  console.log(`\n${warnings.length} warning(s):`);
  for (const w of warnings) console.log(`  - ${w}`);
}
