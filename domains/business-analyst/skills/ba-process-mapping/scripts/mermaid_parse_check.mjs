#!/usr/bin/env node
// Parse-only syntax check for .mmd files using a mermaid package that is ALREADY
// installed somewhere (this script installs and downloads nothing).
//
// Usage:
//   node mermaid_parse_check.mjs --mermaid /path/to/node_modules/mermaid file1.mmd [file2.mmd ...]
//
// Prints "OK <file> <diagramType>" or "ERR <file> <message>" per file and exits 1 if any fail.
// Limits: this checks syntax only (no layout/render). Mermaid needs a browser DOM to
// sanitize labels, so the sanitizer is replaced by a no-op for parsing; do not use
// this script to render untrusted diagrams.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';

const args = process.argv.slice(2);
const i = args.indexOf('--mermaid');
if (i < 0 || !args[i + 1]) {
  console.error('usage: node mermaid_parse_check.mjs --mermaid /path/to/node_modules/mermaid file.mmd ...');
  process.exit(2);
}
const pkgDir = path.resolve(args[i + 1]);
const files = args.filter((_, k) => k !== i && k !== i + 1);
if (!files.length) { console.error('no .mmd files given'); process.exit(2); }
const pkgJson = path.join(pkgDir, 'package.json');
if (!fs.existsSync(pkgJson)) { console.error('not a mermaid package dir: ' + pkgDir); process.exit(2); }
const version = JSON.parse(fs.readFileSync(pkgJson, 'utf8')).version;

// Stub the DOM sanitizer so parse() works in Node (parse only, never render).
try {
  const req = createRequire(pkgJson);
  // Patch the ESM build: that is the instance mermaid's ESM bundle imports.
  let dir = path.dirname(req.resolve('dompurify'));
  while (!fs.existsSync(path.join(dir, 'package.json')) && path.dirname(dir) !== dir) dir = path.dirname(dir);
  const dpPkg = path.join(dir, 'package.json');
  const dpMeta = JSON.parse(fs.readFileSync(dpPkg, 'utf8'));
  const esm = dpMeta.module || (dpMeta.exports && dpMeta.exports['.'] && dpMeta.exports['.'].import) || dpMeta.main;
  const dpPath = path.join(path.dirname(dpPkg), typeof esm === 'string' ? esm : esm.default);
  const dpMod = await import(pathToFileURL(dpPath).href);
  const DP = dpMod.default || dpMod;
  for (const k of ['addHook', 'removeHook', 'removeHooks', 'removeAllHooks', 'setConfig', 'clearConfig']) DP[k] = () => {};
  DP.sanitize = (s) => s;
} catch (e) {
  console.error('warning: could not stub dompurify (' + e.message + '); flowcharts may fail to parse');
}

const entry = path.join(pkgDir, 'dist', 'mermaid.core.mjs');
const mermaid = (await import(pathToFileURL(entry).href)).default;
console.log('mermaid ' + version);
let bad = 0;
for (const f of files) {
  const src = fs.readFileSync(f, 'utf8');
  try {
    const r = await mermaid.parse(src);
    console.log('OK  ' + path.basename(f) + ' ' + (r && r.diagramType ? r.diagramType : ''));
  } catch (e) {
    bad++;
    console.log('ERR ' + path.basename(f) + ' ' + String(e && e.message ? e.message : e).split('\n').slice(0, 4).join(' | '));
  }
}
process.exit(bad ? 1 : 0);
