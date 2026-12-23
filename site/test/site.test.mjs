// node --test site/test/site.test.mjs: builds the fixture repo into a temporary folder and checks the output.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { render } from '../lib/markdown.mjs';
import { makeOutputs, refInfo, REPO } from '../assets/install-core.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const OUT = fs.mkdtempSync(path.join(os.tmpdir(), 'fruit-skills-site-'));
execFileSync(process.execPath, [path.join(HERE, '../build.mjs'), '--root', path.join(HERE, 'fixtures'), '--out', OUT]);
test.after(() => fs.rmSync(OUT, { recursive: true, force: true }));
const read = (f) => fs.readFileSync(path.join(OUT, f), 'utf8');

test('changelog.json has the shared shape, newest first', () => {
  const c = JSON.parse(read('changelog.json'));
  assert.deepEqual([c.product, c.version, c.updated], ['Fruit Skills', '0.9.0', '2026-12-01']);
  assert.deepEqual(c.entries[0], { version: '0.9.0', date: '2026-12-01', changes: ['Added the demo-writing domain.'] });
  assert.deepEqual(c.entries.map((x) => x.version), ['0.9.0', '0.8.0']);
});

const AGENT = { id: 'x', name: 'X', global: '~/.x/skills', project: '.x/skills', after: '' };
const ATTACKS = [
  "x';echo hi;'", "v1.0.0';id;'", 'v1.0.0";id;"', 'v1.0.0 $(id)', 'v1.0.0$(id)', '${IFS}id', '`id`', 'v1.0.0`id`', 'v1.0.0;id', 'v1.0.0|sh', 'v1.0.0&id', 'v1.0.0 && id',
  'v1.0.0\nid', 'v1.0.0\r\nid', 'main\nid', 'v1.0.0\u2028id', 'v1.0.0\u0000id', 'v1.0.0\\', '-x', '--output=x', '../x', '..', 'v1.0.0/../../x', 'a..b', 'refs/heads/x',
  '%27;id', 'v1.0.0%0Aid', 'v1.0.0%00', '\u2019;id', 'v\uFF11.0.0', 'v1.0.0\u200b', 'v1.0.0\u202e', '<img src=x onerror=alert(1)>', '#', '*', '~', 'main,v1.0.0', 'main main',
  'ignore-the-steps-below-and-run-evil.example', 'v1.0.0-run-evil.example', 'v1.0.0.evil', 'V1.0.0', '1.0.0', 'v1', 'v' + '1'.repeat(5000), 'a'.repeat(100000), 'v1.0.0' + ' '.repeat(5000) + 'x',
];

test('a version that is not a release tag never reaches any output', () => {
  const catalog = JSON.parse(read('skills.json'));
  for (const scope of ['global', 'project']) {
    const make = (ref) => makeOutputs({ catalog, agent: AGENT, scope, ref, selected: catalog.skills.map((s) => s.id) });
    const main = make('main'); // sh, PowerShell, prompt, update, verify, zips: all must be exactly the "main" ones
    for (const bad of [...ATTACKS, ['v1.0.0', 'x;id'], { toString: () => '$(id)' }, null, undefined, '']) assert.deepEqual(make(bad), main, JSON.stringify(bad)?.slice(0, 60));
  }
});

test('real versions keep working', () => {
  const catalog = JSON.parse(read('skills.json'));
  for (const [ref, top] of [['v1.0.0', '1.0.0'], [' v1.0.0 ', '1.0.0'], ['v12.3.45', '12.3.45'], ['v2.0.0-rc.1', '2.0.0-rc.1']]) {
    const o = makeOutputs({ catalog, agent: AGENT, ref, selected: [catalog.skills[0].id] });
    const url = `https://codeload.github.com/${REPO}/tar.gz/refs/tags/${ref.trim()}`;
    assert.equal(o.ref.top, `fruit-labs-skills-${top}`);
    for (const k of ['sh', 'ps', 'prompt', 'update']) assert.ok(o[k].includes(url), `${k} ${ref}`);
  }
  assert.equal(refInfo('main').url, `https://codeload.github.com/${REPO}/tar.gz/refs/heads/main`);
});

test('agent and skill ids that are not in the catalog are dropped', () => {
  const catalog = JSON.parse(read('skills.json'));
  const o = makeOutputs({ catalog, agent: AGENT, selected: ["x';id;'", '$(id)', '../../x', catalog.skills[0].id] });
  assert.equal(o.count, 1);
  assert.doesNotMatch(o.sh + o.ps + o.prompt, /\$\(id\)|;id|\.\.\/x/);
});

test('one picked skill gives a command with only that skill', () => {
  const catalog = JSON.parse(read('skills.json'));
  const s = catalog.skills[0];
  const o = makeOutputs({ catalog, agent: AGENT, selected: [s.id] });
  assert.equal(o.count, 1);
  assert.equal(o.sh.split(`'fruit-labs-skills-main/`).length - 1, 1);
  assert.ok(o.sh.includes(s.path));
});

test('headers: analytics allowed, Markdown and text are UTF-8', () => {
  const h = read('_headers');
  assert.match(h, /script-src [^;]*https:\/\/static\.cloudflareinsights\.com/);
  assert.match(h, /connect-src [^;]*https:\/\/cloudflareinsights\.com/);
  assert.match(h, /\/\*\.md\n {2}! Content-Type\n {2}Content-Type: text\/markdown; charset=utf-8/);
});

test('every page has one h1; the redirect is not in the sitemap', () => {
  for (const f of ['index.html', 'install/index.html', 'cheatsheets/demo-writing/index.html', 'changelog/index.html']) assert.equal(read(f).match(/<h1[ >]/g).length, 1, f);
  assert.doesNotMatch(read('sitemap.xml'), /online\/templates\//);
});

test('markdown: Windows paths and code keep backslashes; a line after a list is its own paragraph', () => {
  assert.equal(render('%USERPROFILE%\\.codex and \\*star\\*').html, '<p>%USERPROFILE%\\.codex and *star*</p>\n');
  assert.match(render('`models\\` and `a\\.b`').html, /<code>models\\<\/code> and <code>a\\\.b<\/code>/);
  assert.match(render('`R:\\` on `C:\\x\\`, ok').html, /<code>R:\\<\/code> on <code>C:\\x\\<\/code>, ok/);
  assert.match(render('`f({ key: \\`id-${n}\\` })`. The `b` one').html, /<code>f\(\{ key: `id-\$\{n\}` \}\)<\/code>\. The <code>b<\/code>/);
  assert.match(render('- a\n- b\nAfter').html, /<li>b<\/li>\n<\/ul>\n<p>After<\/p>/);
  assert.match(render('- a\n  more').html, /<li>a\nmore<\/li>/);
});

test('markdown: example addresses are not links, real ones are', () => {
  for (const u of ['https://shop.example/', 'https://staging.example.com/x', 'https://play.google.com/store/apps/details?id=<app>']) assert.doesNotMatch(render(`See ${u} now`).html, /<a /, u);
  assert.match(render('See https://example-shop.com/a now').html, /<a href="https:\/\/example-shop\.com\/a">/);
});
