#!/usr/bin/env node
// Validate every skill: frontmatter, unique names, name == folder, size, sections, privacy, and script syntax.
// Usage: node scripts/validate.mjs [--strict]   (exit 1 on errors; warnings are printed)
import { readdirSync, readFileSync, statSync, existsSync } from "node:fs";
import { join, relative } from "node:path";
import { execFileSync } from "node:child_process";

const ROOT = new URL("..", import.meta.url).pathname;
const strict = process.argv.includes("--strict");
const errors = [], warns = [];
const err = (f, m) => errors.push(`${f}: ${m}`);
const warn = (f, m) => warns.push(`${f}: ${m}`);

const PRIVATE = [
  /\/Users\/(?!you\b|<)[a-z]/i, /msvish/i, /vishwanath(?!\.space)/i, /\b192\.168\.\d+\.\d+/, /\b10\.\d+\.\d+\.\d+\b/,
  /[A-Za-z0-9._%+-]+@(gmail|yahoo|outlook|hotmail)\.com/i, /₹\s?\d/, /\bRM\s?\d{2,}/,
  /(sk|pk|rk)_(live|test)_[A-Za-z0-9]{10,}/, /ghp_[A-Za-z0-9]{20,}/, /AKIA[0-9A-Z]{16}/, /xox[bp]-[A-Za-z0-9-]{10,}/,
];
const SECTIONS = ["## Intake", "## Output levels", "## Workflow", "## Quality bar", "## Common mistakes", "## Verify before done", "## Examples"];

function walk(d, out = []) {
  for (const n of readdirSync(d)) {
    if (n === "node_modules" || n === "__pycache__" || n === "dist" || n.startsWith(".")) continue;
    const p = join(d, n);
    statSync(p).isDirectory() ? walk(p, out) : out.push(p);
  }
  return out;
}

function frontmatter(text) {
  const m = text.match(/^---\n([\s\S]*?)\n---/);
  if (!m) return null;
  const fm = {};
  let key = null;
  for (const line of m[1].split("\n")) {
    const kv = line.match(/^([A-Za-z_][\w-]*):\s*(.*)$/);
    if (kv) { key = kv[1]; fm[key] = kv[2].replace(/^["']|["']$/g, ""); }
    else if (key && /^\s+/.test(line)) {
      const sub = line.match(/^\s+([\w-]+):\s*(.*)$/);
      if (key === "metadata" && sub) { if (typeof fm.metadata !== "object") fm.metadata = {}; fm.metadata[sub[1]] = sub[2].replace(/^["']|["']$/g, ""); }
      else if (key === "description") fm.description = (fm.description.replace(/^[>|]-?$/, "") + " " + line.trim()).trim();
    }
  }
  return fm;
}

const names = new Map();
const domainsDir = join(ROOT, "domains");
let count = 0;
for (const domain of readdirSync(domainsDir).filter(d => statSync(join(domainsDir, d)).isDirectory())) {
  const dd = join(domainsDir, domain);
  const thirdParty = existsSync(join(dd, "NOTICE.md"));
  if (!existsSync(join(dd, "README.md"))) err(`domains/${domain}`, "missing README.md");
  if (!thirdParty && !existsSync(join(dd, "CHEATSHEET.md"))) warn(`domains/${domain}`, "missing CHEATSHEET.md");
  const sd = join(dd, "skills");
  if (!existsSync(sd)) { err(`domains/${domain}`, "no skills/ folder"); continue; }
  for (const skill of readdirSync(sd).filter(s => statSync(join(sd, s)).isDirectory())) {
    const f = join(sd, skill, "SKILL.md"), rel = relative(ROOT, f);
    if (!existsSync(f)) { err(rel, "missing SKILL.md"); continue; }
    count++;
    const text = readFileSync(f, "utf8");
    const fm = frontmatter(text);
    if (!fm) { err(rel, "no frontmatter"); continue; }
    if (fm.name !== skill) err(rel, `name '${fm.name}' != folder '${skill}'`);
    if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(fm.name || "")) err(rel, "name must be kebab-case");
    if (names.has(fm.name)) err(rel, `duplicate name (also ${names.get(fm.name)})`); else names.set(fm.name, rel);
    const dl = (fm.description || "").length;
    if (dl < 50) err(rel, "description too short"); else if (dl > 1024) err(rel, `description ${dl} chars > 1024`);
    if (!thirdParty && fm.name !== "skills-manager-cli") {
      if (!fm.metadata) err(rel, "missing metadata block");
      else for (const k of ["author", "domain", "level", "version", "last_verified"]) if (!fm.metadata[k]) err(rel, `metadata.${k} missing`);
      if (fm.metadata?.domain && fm.metadata.domain !== domain) err(rel, `metadata.domain '${fm.metadata.domain}' != '${domain}'`);
      if (fm.metadata?.level && !["proven", "starter"].includes(fm.metadata.level)) err(rel, "level must be proven|starter");
      for (const s of SECTIONS) if (!text.includes(s)) (strict ? err : warn)(rel, `missing section '${s}'`);
      const lines = text.split("\n").length;
      if (lines > 400) (strict ? err : warn)(rel, `${lines} lines (aim <= 300)`);
      if (!existsSync(join(sd, skill, "references", "sources.md"))) warn(rel, "no references/sources.md");
    }
  }
}

// privacy + syntax over everything shipped (domains, templates, docs)
for (const base of ["domains", "templates", "docs", "README.md"]) {
  const p = join(ROOT, base);
  if (!existsSync(p)) continue;
  const files = statSync(p).isDirectory() ? walk(p) : [p];
  for (const f of files) {
    const rel = relative(ROOT, f);
    if (/\.(png|jpe?g|gif|webp|zip|pdf|blend|glb|wav|mp3|mp4|ttf|otf|woff2?)$/i.test(f)) continue;
    if (rel === "docs/AGENT_BRIEF.md") continue; // internal brief, not shipped to the site
    const t = readFileSync(f, "utf8");
    for (const re of PRIVATE) if (re.test(t)) err(rel, `private/secret pattern ${re}`);
    try {
      if (f.endsWith(".py")) execFileSync("python3", ["-I", "-c", "import ast,sys;ast.parse(open(sys.argv[1]).read())", f], { stdio: "pipe" });
      if (f.endsWith(".sh")) execFileSync("bash", ["-n", f], { stdio: "pipe" });
      if (f.endsWith(".mjs") || f.endsWith(".js")) execFileSync(process.execPath, ["--check", f], { stdio: "pipe" });
      if (f.endsWith(".json")) JSON.parse(t);
    } catch (e) { err(rel, "syntax: " + String(e.stderr || e.message).split("\n")[0]); }
  }
}

for (const w of warns) console.log("WARN ", w);
for (const e of errors) console.log("ERROR", e);
console.log(`\n${count} skills, ${names.size} unique names, ${errors.length} errors, ${warns.length} warnings`);
process.exit(errors.length ? 1 : 0);
