// Pure functions that turn an install choice into prompts and commands.
// Shared by the browser (install picker) and build.mjs (no-JS default output), so both always agree.

export const REPO = 'fruit-labs-org/fruit-labs-skills';
export const SITE = 'https://skills.fruitlabs.online';
const NAME = REPO.split('/')[1];

// Release tags are vX.Y.Z (see AGENTS.md). Free text is refused even when it is shell-safe: the ref also lands in a prompt that an agent reads.
export const validRef = (ref) => /^(main|v\d{1,4}\.\d{1,4}\.\d{1,4}(-(alpha|beta|rc)\.?\d{0,3})?)$/.test(String(ref || '').trim());

export function refInfo(ref) {
  // The ref goes into shell commands and can come from a link, so anything that isn't a release tag falls back to main.
  const r = validRef(ref) ? String(ref).trim() : 'main';
  if (r === 'main') return { ref: 'main', label: 'main (latest)', url: `https://codeload.github.com/${REPO}/tar.gz/refs/heads/main`, top: `${NAME}-main`, isTag: false };
  // GitHub drops a leading "v" from the tag in the archive's top folder name (v1.2.0 -> name-1.2.0).
  return { ref: r, label: `release ${r}`, url: `https://codeload.github.com/${REPO}/tar.gz/refs/tags/${encodeURIComponent(r)}`, top: `${NAME}-${r.replace(/^v(?=\d)/, '')}`, isTag: true };
}

export function targetDir(agent, scope) {
  return scope === 'project' ? agent.project : agent.global;
}

const shDir = (d) => (d.startsWith('~/') ? `"$HOME/${d.slice(2)}"` : `"${d}"`);
const psDir = (d) => (d.startsWith('~/') ? `"$HOME\\${d.slice(2).replace(/\//g, '\\')}"` : `"${d.replace(/\//g, '\\')}"`);
const folderOf = (s) => s.path.split('/').pop();

/** Group a selection into whole domains and single skills, for summaries and plugin/zip output. */
export function summarize(skills, allSkills) {
  const byDomain = new Map();
  for (const s of allSkills) {
    if (!byDomain.has(s.domain)) byDomain.set(s.domain, { total: 0, picked: [] });
    byDomain.get(s.domain).total++;
  }
  for (const s of skills) byDomain.get(s.domain)?.picked.push(s);
  const whole = [], partial = [];
  for (const [d, v] of byDomain) {
    if (!v.picked.length) continue;
    (v.picked.length === v.total ? whole : partial).push({ domain: d, skills: v.picked });
  }
  return { all: skills.length === allSkills.length && skills.length > 0, whole, partial, domains: [...whole, ...partial].map((x) => x.domain) };
}

export function makeOutputs({ catalog, agent, scope = 'global', ref = 'main', selected }) {
  const all = catalog.skills;
  const ids = new Set(selected);
  const skills = all.filter((s) => ids.has(s.id));
  const r = refInfo(ref);
  const dir = targetDir(agent, scope);
  const sum = summarize(skills, all);
  const scopeLabel = scope === 'project' ? 'project scope (this repository only)' : 'global scope (my user account, every project)';
  const where = scope === 'project'
    ? `${dir}/ at the root of the current project (run from the repository root)`
    : `${dir}/ in my home folder`;
  const out = { count: skills.length, dir, ref: r, summary: sum };

  if (!skills.length) {
    const none = 'Pick at least one skill, domain or bundle above.';
    return { ...out, prompt: none, sh: '# ' + none, ps: '# ' + none, verify: '', zips: [], plugin: [], update: none, list: listPrompt(agent, scope, dir), uninstall: none };
  }

  const otherNote = agent.id === 'other'
    ? `\nFirst check your own documentation for the folder you load Agent Skills (SKILL.md folders) from, for ${scope} scope. If you have one, use it instead of ${dir}/ below and tell me which you chose. If you don't support skills, install to ${dir}/ anyway and I'll point you at the files.\n`
    : '';

  const lines = skills.map((s) => `- ${folderOf(s)}  (${s.version ? `v${s.version}, ` : ''}from ${s.path}/)`);
  out.prompt = [
    `Install these Fruit Labs Skills for ${agent.name}, ${scopeLabel}.`,
    otherNote,
    `Source archive: ${r.url}`,
    `Checksums: ${SITE}/skills.json`,
    `Skills folder: ${where}`,
    '',
    `Skills (${skills.length}):`,
    ...lines,
    '',
    'Do it step by step:',
    `1. Make a new empty temporary folder. Download the archive into it and extract it there. It has one top folder, ${r.top}/. Don't run any file from it.`,
    `2. Take only the skill folders listed above (${r.top}/<path>/). Ignore everything else in the archive.`,
    `3. Download skills.json. For each skill, compare the sha256 of every file with that skill's "files" list (shasum -a 256 on macOS/Linux, Get-FileHash on Windows). If a file is missing, extra or different, don't install that skill; show me the mismatch.${r.isTag ? ' skills.json describes the latest site build: if a skill\'s version in the archive differs from skills.json, say so and skip only the checksum for that skill.' : ''}`,
    `4. Show me the full list of files you will write, with their target paths (${dir}/<skill>/...), and ask me before writing anything.`,
    `5. If ${dir}/<skill> already exists, don't overwrite it. Show me the installed and the new version and ask: replace, skip, or keep both.`,
    `6. Create ${dir}/ if needed and copy each approved skill folder to ${dir}/<skill>/ (directly inside the skills folder, not under its domain).`,
    '7. Delete only the temporary folder you made.',
    `8. List what was installed (name, version, path). Then tell me to ${agent.after}`,
  ].join('\n').replace(/\n{3,}/g, '\n\n');

  const members = skills.map((s) => `${r.top}/${s.path}`);
  out.sh = `mkdir -p ${shDir(dir)} && curl -fsSL ${r.url} | tar -xzkf - -C ${shDir(dir)} --strip-components=4 ${members.map((m) => `'${m}'`).join(' ')}`;
  out.ps = `$d = ${psDir(dir)}; New-Item -ItemType Directory -Force -Path $d | Out-Null; $t = Join-Path $env:TEMP "${NAME}.tar.gz"; Invoke-WebRequest -UseBasicParsing -Uri "${r.url}" -OutFile $t; tar -xzkf $t -C $d --strip-components=4 ${members.map((m) => `"${m}"`).join(' ')}; Remove-Item $t`;

  const sums = [];
  for (const s of skills) for (const f of s.files || []) sums.push(`${f.sha256}  ${folderOf(s)}/${f.path}`);
  out.verify = sums.length
    ? `cd ${shDir(dir)} && if command -v shasum >/dev/null 2>&1; then shasum -a 256 -c; else sha256sum -c; fi <<'EOF'\n${sums.join('\n')}\nEOF`
    : '';

  out.zips = sum.all
    ? [{ name: 'all', url: `https://github.com/${REPO}/releases/latest/download/all.zip` }]
    : sum.domains.map((d) => ({ name: d, url: `https://github.com/${REPO}/releases/latest/download/${d}.zip`, partial: sum.partial.some((p) => p.domain === d) }));
  out.plugin = [`/plugin marketplace add ${REPO}`, ...(sum.all ? ['/plugin install all@fruit-labs-skills'] : sum.domains.map((d) => `/plugin install ${d}@fruit-labs-skills`))];

  const names = skills.map(folderOf);
  const only = sum.all ? 'every Fruit Labs skill' : `only these: ${names.join(', ')}`;
  out.update = [
    `Update my Fruit Labs Skills for ${agent.name} (${scopeLabel}) in ${where}.`,
    '',
    `1. Download ${SITE}/skills.json. Find the skill folders in ${dir}/ whose folder name matches a "name" in it. Consider ${only}. Leave every other folder alone.`,
    '2. For each, read metadata.version from its SKILL.md frontmatter and compare it with skills.json. Show me a table: skill, installed version, latest version.',
    '3. Ask me which ones to update. Change nothing before I answer.',
    `4. For each approved skill, download ${r.url} into a new temporary folder, take ${r.top}/<path>/ for that skill, and check every file's sha256 against skills.json. Stop on any mismatch.`,
    `5. Move the old folder to a backup outside the skills folder (~/.fruit-labs-skills-backup/<date>/<skill>/), then copy the new folder to ${dir}/<skill>/.`,
    '6. Delete only the temporary folder you made. List what changed (skill, old version, new version) and where the backups are.',
  ].join('\n');

  out.list = listPrompt(agent, scope, dir);

  out.uninstall = [
    `Uninstall Fruit Labs Skills for ${agent.name} (${scopeLabel}) from ${where}.`,
    '',
    `Skills to remove (${names.length}): ${names.join(', ')}`,
    '',
    `1. For each name, check that ${dir}/<name>/SKILL.md exists and that its frontmatter name matches. Skip anything that doesn't match and tell me.`,
    '2. Show me the exact folders you will delete and how many files each has. Ask me to confirm.',
    `3. After I confirm, delete only those folders. Never delete ${dir}/ itself or any other folder.`,
    '4. List what was removed and what was skipped.',
  ].join('\n');

  return out;
}

function listPrompt(agent, scope, dir) {
  return [
    `List the Agent Skills installed for ${agent.name} in ${scope === 'project' ? `${dir}/ in this project` : `${dir}/ in my home folder`}. Change nothing.`,
    '',
    `1. For every folder in ${dir}/ that has a SKILL.md, read the frontmatter: name, metadata.version, metadata.author.`,
    `2. Download ${SITE}/skills.json and mark which skills are Fruit Labs Skills and whether a newer version exists.`,
    '3. Show me a table: skill, version, Fruit Labs (yes/no), update available (yes/no), path.',
  ].join('\n');
}
