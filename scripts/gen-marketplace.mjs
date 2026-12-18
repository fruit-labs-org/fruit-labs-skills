#!/usr/bin/env node
// Generate .claude-plugin/marketplace.json: one plugin per domain plus "all".
// Run after adding or removing a domain: node scripts/gen-marketplace.mjs
import { readdirSync, readFileSync, writeFileSync, existsSync, statSync } from "node:fs";
import { join } from "node:path";

const ROOT = new URL("..", import.meta.url).pathname;
const VERSION = JSON.parse(readFileSync(join(ROOT, "version.json"), "utf8")).version;
const domains = readdirSync(join(ROOT, "domains"))
  .filter(d => existsSync(join(ROOT, "domains", d, "skills")) && statSync(join(ROOT, "domains", d)).isDirectory())
  .sort();

const blurb = d => {
  const p = join(ROOT, "domains", d, "README.md");
  if (!existsSync(p)) return `${d} skills`;
  const line = readFileSync(p, "utf8").split("\n").find(l => l.trim() && !l.startsWith("#"));
  return (line || `${d} skills`).replace(/[*_`]/g, "").trim().slice(0, 240);
};

const plugins = domains.map(d => ({
  name: d,
  source: `./domains/${d}`,
  description: blurb(d),
  version: VERSION,
  category: d === "voice-ai-elevenlabs" ? "third-party" : "skills",
  tags: [d, "skills", "fruit-labs"],
  strict: false,
}));
plugins.unshift({
  name: "all",
  source: "./",
  description: "Every Fruit Labs skill in every domain, in one install.",
  version: VERSION,
  category: "skills",
  tags: ["all", "skills", "fruit-labs"],
  strict: false,
  skills: domains.map(d => `./domains/${d}/skills`),
});

const out = {
  $schema: "https://json.schemastore.org/claude-code-marketplace.json",
  name: "fruit-labs-skills",
  owner: { name: "Fruit Labs", url: "https://fruitlabs.online" },
  description: "Senior-expert skills for every field, learned from real-time work. Works with any AI agent.",
  version: VERSION,
  plugins,
};
writeFileSync(join(ROOT, ".claude-plugin", "marketplace.json"), JSON.stringify(out, null, 2) + "\n");
console.log(`marketplace.json: ${plugins.length} plugins (${domains.length} domains + all)`);
