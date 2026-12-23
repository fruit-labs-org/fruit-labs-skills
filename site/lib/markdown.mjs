// Tiny, dependency-free frontmatter (YAML subset) and Markdown (CommonMark/GFM subset) parser.
// Raw HTML in Markdown is always escaped: content comes from many authors, so nothing is trusted.

export function escapeHtml(s) {
  return String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}

export function slugify(s) {
  return String(s).toLowerCase().replace(/<[^>]*>/g, '').replace(/&[a-z#0-9]+;/g, '').replace(/[`*~[\]()]/g, '')
    .replace(/[^\p{L}\p{N}\s_-]/gu, '').trim().replace(/\s+/g, '-').replace(/-+/g, '-') || 'section';
}

/* ---------------- Frontmatter ---------------- */

export function splitFrontmatter(text) {
  const src = String(text).replace(/^\uFEFF/, '').replace(/\r\n?/g, '\n');
  const m = /^---[ \t]*\n([\s\S]*?)\n---[ \t]*(?:\n|$)/.exec(src);
  if (!m) return { data: {}, body: src, error: null, hasFrontmatter: false };
  try {
    return { data: parseYaml(m[1]), body: src.slice(m[0].length), error: null, hasFrontmatter: true };
  } catch (e) {
    return { data: {}, body: src.slice(m[0].length), error: e.message, hasFrontmatter: true };
  }
}

function scalar(raw) {
  let v = raw.trim();
  if (v === '') return '';
  if (v[0] === '"') { try { return JSON.parse(v); } catch { return v.slice(1, v.lastIndexOf('"')); } }
  if (v[0] === "'") return v.slice(1, v.lastIndexOf("'")).replace(/''/g, "'");
  if (v[0] === '{' || v[0] === '[') return flow(v);
  v = v.replace(/\s+#.*$/, '');
  if (/^(true|false)$/i.test(v)) return v.toLowerCase() === 'true';
  if (/^(null|~)$/i.test(v)) return null;
  return v; // numbers stay strings: versions like 1.10 must not become 1.1
}

function flow(v) {
  try { return JSON.parse(v); } catch { /* fall through */ }
  // Loose flow mapping/sequence: {a: b, c: [d, e]} with unquoted words.
  const json = v.replace(/([{,]\s*)([A-Za-z0-9_\-./]+)\s*:/g, '$1"$2":')
    .replace(/:\s*([A-Za-z_][^,{}[\]"]*?)\s*(?=[,}])/g, (m0, w) => (/^(true|false|null)$/.test(w) ? `: ${w}` : `: ${JSON.stringify(w)}`))
    .replace(/([[,]\s*)([A-Za-z_][^,[\]"{}]*?)\s*(?=[,\]])/g, (m0, p, w) => `${p}${JSON.stringify(w)}`);
  try { return JSON.parse(json); } catch { return v; }
}

export function parseYaml(text) {
  const lines = text.split('\n');
  let i = 0;
  const indentOf = (l) => l.match(/^ */)[0].length;
  const skip = () => { while (i < lines.length && (/^\s*$/.test(lines[i]) || /^\s*#/.test(lines[i]))) i++; };

  function block(indent, style) {
    // Block scalar (| or >) whose lines are indented more than `indent`.
    const out = [];
    let base = null;
    while (i < lines.length) {
      const l = lines[i];
      if (/^\s*$/.test(l)) { out.push(''); i++; continue; }
      const ind = indentOf(l);
      if (ind <= indent) break;
      if (base === null) base = ind;
      out.push(l.slice(Math.min(base, ind)));
      i++;
    }
    while (out.length && out[out.length - 1] === '') out.pop();
    const keep = style.includes('+');
    const strip = style.includes('-');
    let s;
    if (style[0] === '|') s = out.join('\n');
    else s = out.reduce((acc, l, k) => (k === 0 ? l : l === '' ? acc + '\n' : acc.endsWith('\n') ? acc + l : acc + ' ' + l), '');
    return strip ? s : keep ? s + '\n' : s;
  }

  function parseNode(indent) {
    skip();
    if (i >= lines.length) return null;
    const first = lines[i];
    const ind = indentOf(first);
    if (ind < indent) return null;
    if (/^\s*- /.test(first) || /^\s*-$/.test(first)) return parseSeq(ind);
    return parseMap(ind);
  }

  function valueAfter(rest, ind) {
    const r = rest.trim();
    if (/^[|>][+-]?\d*$/.test(r)) { i++; return block(ind, r); }
    if (r === '') { i++; skip(); if (i < lines.length && indentOf(lines[i]) > ind) return parseNode(indentOf(lines[i])); if (i < lines.length && indentOf(lines[i]) === ind && /^\s*- /.test(lines[i])) return parseSeq(ind); return null; }
    i++;
    // Plain or quoted scalar continued on more-indented lines.
    let v = r;
    if (!/^["'{[]/.test(r) || ((r[0] === '"' || r[0] === "'") && !r.endsWith(r[0]))) {
      while (i < lines.length && !/^\s*$/.test(lines[i]) && indentOf(lines[i]) > ind && !/^\s*#/.test(lines[i])) { v += ' ' + lines[i].trim(); i++; }
    }
    return scalar(v);
  }

  function parseMap(ind) {
    const obj = {};
    while (true) {
      skip();
      if (i >= lines.length) break;
      const l = lines[i];
      const li = indentOf(l);
      if (li < ind) break;
      if (li > ind) throw new Error(`Bad indentation on line ${i + 1}: "${l.trim()}"`);
      const m = /^\s*("[^"]*"|'[^']*'|[^:#][^:]*?)\s*:(?:\s+(.*)|\s*)$/.exec(l);
      if (!m) throw new Error(`Cannot parse line ${i + 1}: "${l.trim()}"`);
      const key = m[1].replace(/^["']|["']$/g, '');
      obj[key] = valueAfter(m[2] ?? '', ind);
    }
    return obj;
  }

  function parseSeq(ind) {
    const arr = [];
    while (true) {
      skip();
      if (i >= lines.length) break;
      const l = lines[i];
      if (indentOf(l) !== ind || !/^\s*-( |$)/.test(l)) break;
      const rest = l.replace(/^\s*-\s?/, '');
      if (/^[^"'{[][^:]*:(\s|$)/.test(rest)) {
        // "- key: value" starts a mapping item: rewrite the line in place and parse a map.
        lines[i] = ' '.repeat(ind + 2) + rest;
        arr.push(parseMap(ind + 2));
      } else {
        arr.push(valueAfter(rest, ind));
      }
    }
    return arr;
  }

  const res = parseNode(0);
  return res && typeof res === 'object' && !Array.isArray(res) ? res : {};
}

/* ---------------- Markdown ---------------- */

const RE_FENCE = /^ {0,3}(`{3,}|~{3,})\s*([^`\s]*)[^`]*$/;
const RE_HEAD = /^ {0,3}(#{1,6})(?:[ \t]+(.*?))?(?:[ \t]+#+)?[ \t]*$/;
const RE_HR = /^ {0,3}([-*_])(?:[ \t]*\1){2,}[ \t]*$/;
const RE_LIST = /^( *)([-*+]|\d{1,9}[.)])( +|$)/;
const RE_QUOTE = /^ {0,3}> ?/;
const isTableSep = (l) => /^\s*\|?\s*:?-{1,}:?\s*(\|\s*:?-{1,}:?\s*)*\|?\s*$/.test(l) && l.includes('-') && (l.includes('|') || /^\s*:?-+:?\s*$/.test(l) === false);

function splitRow(l) {
  let s = l.trim();
  if (s.startsWith('|')) s = s.slice(1);
  if (s.endsWith('|') && !s.endsWith('\\|')) s = s.slice(0, -1);
  const cells = [];
  let cur = '', code = false;
  for (let k = 0; k < s.length; k++) {
    const c = s[k];
    if (c === '\\' && s[k + 1] === '|') { cur += '|'; k++; continue; }
    if (c === '`') code = !code;
    if (c === '|' && !code) { cells.push(cur.trim()); cur = ''; continue; }
    cur += c;
  }
  cells.push(cur.trim());
  return cells;
}

/**
 * render(markdown, opts) -> { html, headings: [{level, text, id}], title }
 * opts.resolveHref(href) -> href   rewrite relative links
 * opts.codeLink(text) -> href|null turn `code` spans that name a file into links
 * opts.shiftHeadings: number       add to heading levels (e.g. 1 to make # into h2)
 * opts.dropTitle: boolean          drop the first h1 (returned as title)
 */
export function render(md, opts = {}) {
  const ctx = { opts, headings: [], ids: new Map(), title: null, droppedTitle: false };
  const lines = String(md).replace(/\r\n?/g, '\n').replace(/\t/g, '    ').split('\n');
  const html = blocks(lines, ctx);
  return { html, headings: ctx.headings, title: ctx.title };
}

function uniqueId(ctx, text) {
  const base = slugify(text);
  const n = ctx.ids.get(base) || 0;
  ctx.ids.set(base, n + 1);
  return n ? `${base}-${n}` : base;
}

function startsBlock(l) {
  return RE_FENCE.test(l) || RE_HEAD.test(l) || RE_HR.test(l) || RE_QUOTE.test(l) || /^ {0,3}([-*+]|\d{1,9}[.)]) +\S/.test(l);
}

function blocks(lines, ctx) {
  let out = '';
  let i = 0;
  while (i < lines.length) {
    const l = lines[i];
    if (/^\s*$/.test(l)) { i++; continue; }

    let m = RE_FENCE.exec(l);
    if (m) {
      const fence = m[1], lang = m[2];
      const ind = l.match(/^ */)[0].length;
      const body = [];
      i++;
      while (i < lines.length && !new RegExp(`^ {0,3}${fence[0] === '`' ? '`' : '~'}{${fence.length},}\\s*$`).test(lines[i])) {
        body.push(lines[i].replace(new RegExp(`^ {0,${ind}}`), ''));
        i++;
      }
      i++;
      out += `<pre><code${lang ? ` class="language-${escapeHtml(lang)}"` : ''}>${escapeHtml(body.join('\n'))}</code></pre>\n`;
      continue;
    }

    m = RE_HEAD.exec(l);
    if (m) {
      const text = (m[2] || '').trim();
      i++;
      let level = m[1].length;
      if (level === 1 && !ctx.title) {
        ctx.title = plainText(text);
        if (ctx.opts.dropTitle && !ctx.droppedTitle) { ctx.droppedTitle = true; continue; }
      }
      level = Math.min(6, level + (ctx.opts.shiftHeadings || 0));
      const id = uniqueId(ctx, plainText(text));
      ctx.headings.push({ level, text: plainText(text), id });
      out += `<h${level} id="${id}">${inline(text, ctx)}</h${level}>\n`;
      continue;
    }

    if (RE_HR.test(l)) { out += '<hr>\n'; i++; continue; }

    if (RE_QUOTE.test(l)) {
      const q = [];
      while (i < lines.length && !/^\s*$/.test(lines[i]) && (RE_QUOTE.test(lines[i]) || q.length)) {
        if (!RE_QUOTE.test(lines[i]) && startsBlock(lines[i])) break;
        q.push(lines[i].replace(RE_QUOTE, ''));
        i++;
      }
      out += `<blockquote>\n${blocks(q, ctx)}</blockquote>\n`;
      continue;
    }

    if (l.includes('|') && i + 1 < lines.length && isTableSep(lines[i + 1]) && lines[i + 1].includes('|')) {
      const head = splitRow(l);
      const aligns = splitRow(lines[i + 1]).map((c) => (c.startsWith(':') && c.endsWith(':') ? 'center' : c.endsWith(':') ? 'right' : c.startsWith(':') ? 'left' : ''));
      i += 2;
      const rows = [];
      while (i < lines.length && !/^\s*$/.test(lines[i]) && lines[i].includes('|')) { rows.push(splitRow(lines[i])); i++; }
      const cell = (tag, c, k) => `<${tag}${aligns[k] ? ` style="text-align:${aligns[k]}"` : ''}>${inline(c ?? '', ctx)}</${tag}>`;
      out += `<div class="tablewrap"><table>\n<thead><tr>${head.map((c, k) => cell(String(c ?? '').trim() ? 'th' : 'td', c, k)).join('')}</tr></thead>\n<tbody>\n${rows.map((r) => `<tr>${head.map((_, k) => cell('td', r[k], k)).join('')}</tr>`).join('\n')}\n</tbody></table></div>\n`;
      continue;
    }

    m = RE_LIST.exec(l);
    if (m && (m[3] !== '' || true) && /\S/.test(l.slice(m[0].length) || 'x')) {
      const r = list(lines, i, ctx);
      out += r.html;
      i = r.next;
      continue;
    }

    // Paragraph
    const p = [];
    while (i < lines.length && !/^\s*$/.test(lines[i])) {
      if (p.length && /^ {0,3}(=+|-+)\s*$/.test(lines[i])) { p.push(lines[i]); i++; break; }
      if (p.length && (startsBlock(lines[i]) || (lines[i].includes('|') && i + 1 < lines.length && isTableSep(lines[i + 1]) && lines[i + 1].includes('|')))) break;
      p.push(lines[i]);
      i++;
    }
    // Setext headings
    if (p.length > 1 && /^ {0,3}(=+|-+)\s*$/.test(p[p.length - 1])) {
      const level = p[p.length - 1].trim()[0] === '=' ? 1 : 2;
      const text = p.slice(0, -1).join(' ').trim();
      const id = uniqueId(ctx, plainText(text));
      const lv = Math.min(6, level + (ctx.opts.shiftHeadings || 0));
      ctx.headings.push({ level: lv, text: plainText(text), id });
      out += `<h${lv} id="${id}">${inline(text, ctx)}</h${lv}>\n`;
      continue;
    }
    out += `<p>${inline(p.map((x) => x.replace(/^ {1,3}/, '')).join('\n'), ctx)}</p>\n`;
  }
  return out;
}

function list(lines, start, ctx) {
  const first = RE_LIST.exec(lines[start]);
  const baseIndent = first[1].length;
  const ordered = /\d/.test(first[2]);
  const startNum = ordered ? parseInt(first[2], 10) : 1;
  const items = [];
  let i = start;
  let loose = false;
  let sawBlank = false;
  while (i < lines.length) {
    const m = RE_LIST.exec(lines[i]);
    if (!m || m[1].length !== baseIndent || /\d/.test(m[2]) !== ordered) {
      if (m && m[1].length < baseIndent) break;
      if (!m || m[1].length !== baseIndent) break;
      break;
    }
    if (sawBlank) loose = true;
    sawBlank = false;
    const contentIndent = m[0].length && m[3] ? m[0].length : baseIndent + m[2].length + 1;
    const body = [lines[i].slice(m[0].length)];
    i++;
    while (i < lines.length) {
      const l = lines[i];
      if (/^\s*$/.test(l)) {
        // Blank line: continue only if the next non-blank line is indented into this item.
        let j = i + 1;
        while (j < lines.length && /^\s*$/.test(lines[j])) j++;
        if (j < lines.length && lines[j].match(/^ */)[0].length >= contentIndent) { for (; i < j; i++) body.push(''); continue; }
        sawBlank = true;
        i = j;
        break;
      }
      const ind = l.match(/^ */)[0].length;
      if (ind >= contentIndent) { body.push(l.slice(contentIndent)); i++; continue; }
      break; // a line that isn't indented into the item is a new paragraph, not part of the last item
    }
    if (body.slice(1).some((b, k) => b === '' && body[k + 2] !== undefined && body[k + 2] !== '' && !RE_LIST.test(body[k + 2]))) loose = true;
    items.push(body);
    if (i < lines.length) {
      const nm = RE_LIST.exec(lines[i]);
      if (!nm || nm[1].length !== baseIndent) break;
    }
  }
  const tag = ordered ? 'ol' : 'ul';
  let html = `<${tag}${ordered && startNum !== 1 ? ` start="${startNum}"` : ''}>\n`;
  for (const body of items) {
    let task = '';
    const tm = /^\[( |x|X)\]\s+/.exec(body[0]);
    if (tm) { task = `<input type="checkbox" disabled${tm[1] !== ' ' ? ' checked' : ''} aria-label="${tm[1] !== ' ' ? 'done' : 'not done'}"> `; body[0] = body[0].slice(tm[0].length); }
    let inner = blocks(body, ctx);
    if (!loose) inner = inner.replace(/^<p>([\s\S]*?)<\/p>\n/, '$1\n').replace(/\n$/, '');
    html += `<li${task ? ' class="task"' : ''}>${task}${inner}</li>\n`;
  }
  return { html: html + `</${tag}>\n`, next: i };
}

export function plainText(s) {
  return String(s).replace(/`([^`]*)`/g, '$1').replace(/!?\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/(\*\*|\*|~~)(.+?)\1/g, '$2').replace(/(^|[^\w])(__?)(?=\S)(.+?)\2(?!\w)/g, '$1$3').replace(/\\(?!\.\w)([\\`*_{}[\]()#+\-.!|])/g, '$1').trim();
}

function safeUrl(u) {
  const t = String(u).trim();
  if (/^(javascript|vbscript|data):/i.test(t.replace(/[\s\u0000-\u001f]/g, ''))) return '#';
  return t;
}

function inline(text, ctx) {
  const store = [];
  const keep = (html) => `\u0000${store.push(html) - 1}\u0000`;
  const resolve = (h) => (ctx.opts.resolveHref ? ctx.opts.resolveHref(h) : h);
  let s = String(text);

  // A template literal inside a code span, `f(\`x-${n}\`)`: the escaped ticks belong to the code.
  s = s.replace(/(?<![\\`])`((?:[^`\\]|\\[^`])*\\`[^`\s][^`]*\\`[^`]*)`(?!`)/g, (_, code) => keep(`<code>${escapeHtml(code.replace(/\\`/g, '`'))}</code>`));
  // Code spans
  s = s.replace(/(?<!\\)(`+)([\s\S]*?[^`])\1(?!`)/g, (_, ticks, code) => {
    const c = code.replace(/\n/g, ' ');
    const trimmed = /^ .* $/.test(c) && c.trim() ? c.slice(1, -1) : c;
    const href = ctx.opts.codeLink ? ctx.opts.codeLink(trimmed) : null;
    const codeHtml = `<code>${escapeHtml(trimmed)}</code>`;
    return keep(href ? `<a href="${escapeHtml(href)}">${codeHtml}</a>` : codeHtml);
  });
  // Backslash escapes, after code spans so code keeps its backslashes. "\.name" stays as it is: it is a Windows path.
  s = s.replace(/\\(?!\.\w)([\\`*_{}[\]()#+\-.!|<>~])/g, (_, c) => keep(escapeHtml(c)));
  // Autolinks <https://...>
  s = s.replace(/<((?:https?|mailto):[^\s<>]+)>/g, (_, u) => keep(`<a href="${escapeHtml(safeUrl(u))}">${escapeHtml(u.replace(/^mailto:/, ''))}</a>`));
  // Images
  s = s.replace(/!\[([^\]]*)\]\(\s*<?([^\s)>]+)>?(?:\s+"([^"]*)")?\s*\)/g, (_, alt, src, title) =>
    keep(`<img src="${escapeHtml(safeUrl(resolve(src)))}" alt="${escapeHtml(alt)}"${title ? ` title="${escapeHtml(title)}"` : ''} loading="lazy">`));
  // Links (allow one level of nested brackets in the label)
  s = s.replace(/\[((?:[^[\]]|\[[^\]]*\])*)\]\(\s*<?([^\s)>]*(?:\([^\s)]*\)[^\s)>]*)*)>?(?:\s+"([^"]*)")?\s*\)/g, (_, label, href, title) =>
    keep(`<a href="${escapeHtml(safeUrl(resolve(href)))}"${title ? ` title="${escapeHtml(title)}"` : ''}>${inline(label, { ...ctx, opts: { ...ctx.opts, codeLink: null } })}</a>`));
  // Bare URLs
  s = s.replace(/(^|[\s(])(https?:\/\/[^\s<>"'`]+[^\s<>"'`.,;:!?)\]])/g, (m, pre, u, at, all) => {
    // Example addresses and templates such as https://host/?id=<app> are text, not links that lead nowhere.
    if (/^https?:\/\/([\w-]+\.)*example(\.(com|org|net))?(?![\w.-])/.test(u) || all[at + m.length] === '<') return pre + keep(escapeHtml(u));
    return pre + keep(`<a href="${escapeHtml(u)}">${escapeHtml(u)}</a>`);
  });

  s = escapeHtml(s);
  s = s.replace(/\*\*(?=\S)([\s\S]*?\S)\*\*/g, '<strong>$1</strong>')
    .replace(/(^|[^\w])__(?=\S)([\s\S]*?\S)__(?!\w)/g, '$1<strong>$2</strong>')
    .replace(/(^|[^*\w])\*(?=[^\s*])([\s\S]*?[^\s*])\*(?!\*)/g, '$1<em>$2</em>')
    .replace(/(^|[^\w])_(?=[^\s_])([\s\S]*?[^\s_])_(?!\w)/g, '$1<em>$2</em>')
    .replace(/~~(?=\S)([\s\S]*?\S)~~/g, '<del>$1</del>')
    .replace(/(?: {2,}|\\)\n/g, '<br>\n');
  return s.replace(/\u0000(\d+)\u0000/g, (_, n) => store[n]).replace(/\u0000(\d+)\u0000/g, (_, n) => store[n]);
}
