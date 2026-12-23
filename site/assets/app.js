// Fruit Labs Skills: theme, copy buttons, search, install picker. Vanilla JS, no dependencies.
import { makeOutputs, validRef } from './install-core.mjs';

const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];

/* ---------- Theme ---------- */
const themeBtn = $('#theme');
function currentTheme() {
  return document.documentElement.dataset.theme || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
}
function paintThemeBtn() {
  if (!themeBtn) return;
  const dark = currentTheme() === 'dark';
  themeBtn.setAttribute('aria-label', dark ? 'Switch to light mode' : 'Switch to dark mode');
  themeBtn.setAttribute('aria-pressed', String(dark));
}
themeBtn?.addEventListener('click', () => {
  const next = currentTheme() === 'dark' ? 'light' : 'dark';
  document.documentElement.dataset.theme = next;
  try { localStorage.setItem('theme', next); } catch {}
  paintThemeBtn();
});
paintThemeBtn();

/* ---------- Copy ---------- */
const live = $('#live');
function announce(msg) { if (live) { live.textContent = ''; setTimeout(() => (live.textContent = msg), 30); } }
async function copyText(text) {
  try { await navigator.clipboard.writeText(text); return true; } catch {
    const ta = document.createElement('textarea');
    ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
    document.body.append(ta); ta.select();
    let ok = false; try { ok = document.execCommand('copy'); } catch {}
    ta.remove(); return ok;
  }
}
document.addEventListener('click', async (e) => {
  const btn = e.target.closest('[data-copy]');
  if (btn) {
    const src = btn.dataset.copy;
    let text = '';
    if (src.startsWith('#')) { const el = $(src); text = el ? ('value' in el && el.tagName === 'TEXTAREA' ? el.value : el.textContent) : ''; }
    else text = src;
    if (btn.dataset.prefix) text = btn.dataset.prefix + text;
    const ok = await copyText(text);
    btn.dataset.label ||= btn.textContent; // a second click must not save "Copied" as the label
    clearTimeout(btn.copyTimer);
    btn.textContent = ok ? 'Copied' : 'Copy failed';
    btn.classList.toggle('copied', ok);
    announce(ok ? 'Copied to clipboard' : 'Copy failed. Select the text and copy it by hand.');
    btn.copyTimer = setTimeout(() => { btn.textContent = btn.dataset.label; btn.classList.remove('copied'); }, 1600);
  }
  if (e.target.closest('[data-print]')) window.print();
});

/* ---------- Catalog (skills.json), loaded once ---------- */
let catalogPromise;
function loadCatalog() {
  catalogPromise ||= fetch('/skills.json').then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); });
  return catalogPromise;
}

/* ---------- Search ---------- */
for (const box of $$('[data-search]')) {
  const input = $('input', box);
  const list = $('.results', box);
  const status = $('.search-status', box);
  let timer;
  input.addEventListener('input', () => {
    clearTimeout(timer);
    timer = setTimeout(async () => {
      const q = input.value.trim().toLowerCase();
      if (!q) { list.innerHTML = ''; status.textContent = ''; return; }
      let cat;
      try { cat = await loadCatalog(); } catch { status.textContent = 'Search could not load the skill list.'; return; }
      const words = q.split(/\s+/);
      const scored = [];
      for (const s of cat.skills) {
        const hay = `${s.name} ${s.title || ''} ${s.domain} ${s.domain_title || ''} ${s.description}`.toLowerCase();
        if (!words.every((w) => hay.includes(w))) continue;
        const score = (s.name.includes(q) ? 3 : 0) + ((s.title || '').toLowerCase().includes(q) ? 2 : 0) + (s.domain.includes(q) ? 1 : 0);
        scored.push([score, s]);
      }
      scored.sort((a, b) => b[0] - a[0] || a[1].name.localeCompare(b[1].name));
      const top = scored.slice(0, 12);
      list.innerHTML = '';
      for (const [, s] of top) {
        const li = document.createElement('li');
        const a = document.createElement('a');
        a.href = s.page_url.replace(/^https?:\/\/[^/]+/, '');
        const b = document.createElement('strong'); b.textContent = s.title || s.name;
        const sm = document.createElement('small'); sm.textContent = `${s.domain_title || s.domain} · ${s.description.slice(0, 140)}${s.description.length > 140 ? '…' : ''}`;
        a.append(b, sm); li.append(a); list.append(li);
      }
      status.textContent = scored.length ? `${scored.length} skill${scored.length === 1 ? '' : 's'} found${scored.length > top.length ? `, showing ${top.length}` : ''}.` : 'No skills match. Try another word.';
    }, 120);
  });
}

/* ---------- Install picker ---------- */
const picker = $('#picker');
if (picker) initPicker(picker);

function initPicker(root) {
  const agents = JSON.parse($('#agents-data').textContent).agents;
  const fixed = root.dataset.fixed || '';
  const tree = $('.tree', root);
  const boxes = tree ? $$('input[data-skill]', tree) : [];
  const domBoxes = tree ? $$('input[data-domain]', tree) : [];
  const allBox = $('#pick-all', root);
  const status = $('.status', root);
  const refInput = $('#ref', root);
  const params = new URLSearchParams(location.search);
  let catalog = null;

  // Restore state from the URL: ?skills=a/b,c/*&agent=codex&scope=project&ref=v1.0.0&bundle=web-agency
  const setRadio = (name, v) => { const el = $(`input[name="${name}"][value="${CSS.escape(v)}"]`, root); if (el) el.checked = true; };
  if (params.get('agent')) setRadio('agent', params.get('agent'));
  if (params.get('scope')) setRadio('scope', params.get('scope'));
  if (params.get('ref') && refInput) refInput.value = params.get('ref');
  if (tree) {
    const bundle = params.get('bundle');
    const want = (params.get('skills') || '').split(',').filter(Boolean);
    if (bundle) { const b = $(`[data-bundle="${CSS.escape(bundle)}"]`, root); if (b) JSON.parse(b.dataset.ids).forEach((id) => want.push(id)); }
    if (want.length) {
      boxes.forEach((b) => { b.checked = want.includes(b.value) || want.includes(`${b.value.split('/')[0]}/*`) || want.includes('*'); });
    }
  }

  const selected = () => (fixed ? [fixed] : boxes.filter((b) => b.checked).map((b) => b.value));
  const agentId = () => ($('input[name="agent"]:checked', root) || {}).value || 'claude-code';
  const scope = () => ($('input[name="scope"]:checked', root) || {}).value || 'global';

  function syncTree() {
    for (const d of domBoxes) {
      const kids = boxes.filter((b) => b.dataset.skill === d.dataset.domain);
      const n = kids.filter((b) => b.checked).length;
      d.checked = n === kids.length && n > 0;
      d.indeterminate = n > 0 && n < kids.length;
      const c = $(`#count-${CSS.escape(d.dataset.domain)}`, root);
      if (c) c.textContent = `${n}/${kids.length}`;
    }
    if (allBox) {
      const n = boxes.filter((b) => b.checked).length;
      allBox.checked = n === boxes.length && n > 0;
      allBox.indeterminate = n > 0 && n < boxes.length;
    }
  }

  function render() {
    if (tree) syncTree();
    const sel = selected();
    const agent = agents.find((a) => a.id === agentId()) || agents[0];
    const sc = scope();
    if (status) status.textContent = sel.length ? `${sel.length} skill${sel.length === 1 ? '' : 's'} selected` : 'No skills selected';
    $$('[data-agent-note]', root).forEach((el) => {
      const dir = sc === 'project' ? agent.project : agent.global;
      el.innerHTML = '';
      const p = document.createElement('p'); p.className = 'small';
      p.append('Installs to ');
      const code = document.createElement('code'); code.textContent = dir + '/'; p.append(code);
      p.append(sc === 'project' ? ' at the root of your project.' : ' in your home folder.');
      el.append(p);
      if (agent.status !== 'verified') {
        const n = document.createElement('p'); n.className = 'note-caveat'; n.textContent = agent.notes; el.append(n);
      }
    });
    $$('[data-only-agent]', root).forEach((el) => { el.hidden = el.dataset.onlyAgent !== agent.id; });
    $$('[data-not-agent]', root).forEach((el) => { el.hidden = el.dataset.notAgent === agent.id; });

    if (refInput) {
      const bad = !!refInput.value.trim() && !validRef(refInput.value);
      refInput.setAttribute('aria-invalid', String(bad));
      const err = $('#ref-error', root);
      if (err) err.textContent = bad ? 'That is not a release tag, so the commands use main.' : '';
    }

    if (!catalog) return;
    const out = makeOutputs({ catalog, agent, scope: sc, ref: refInput ? refInput.value : 'main', selected: sel });
    for (const el of $$('[data-out]', root)) {
      const k = el.dataset.out;
      if (k === 'plugin') el.textContent = out.plugin.join('\n') || out.sh.replace(/^# /, '');
      else if (k in out) el.textContent = out[k] || '';
    }
    const zips = $('[data-zips]', root);
    if (zips) {
      zips.innerHTML = '';
      if (!out.zips.length) { const li = document.createElement('li'); li.textContent = out.update; zips.append(li); }
      for (const z of out.zips) {
        const li = document.createElement('li');
        const a = document.createElement('a'); a.href = z.url; a.textContent = `${z.name}.zip`;
        li.append(a);
        if (z.partial) li.append(' (whole domain; keep only the skills you picked)');
        zips.append(li);
      }
    }
    const verifyBox = $('[data-verify-box]', root);
    if (verifyBox) verifyBox.hidden = !out.verify;

    if (!fixed) {
      const u = new URL(location.href);
      const whole = out.summary.all ? ['*'] : [...out.summary.whole.map((w) => `${w.domain}/*`), ...out.summary.partial.flatMap((p) => p.skills.map((s) => s.id))];
      u.searchParams.delete('bundle');
      whole.length ? u.searchParams.set('skills', whole.join(',')) : u.searchParams.set('skills', 'none'); // so a reload keeps the empty choice
      u.searchParams.set('agent', agent.id);
      u.searchParams.set('scope', sc);
      if (out.ref.isTag) u.searchParams.set('ref', out.ref.ref); else u.searchParams.delete('ref');
      history.replaceState(null, '', u);
    }
  }

  root.addEventListener('change', (e) => {
    const t = e.target;
    if (t === allBox) boxes.forEach((b) => (b.checked = allBox.checked));
    else if (t.dataset.domain) boxes.filter((b) => b.dataset.skill === t.dataset.domain).forEach((b) => (b.checked = t.checked));
    render();
  });
  refInput?.addEventListener('input', render);

  root.addEventListener('click', (e) => {
    const tg = e.target.closest('.toggle');
    if (tg) {
      const open = tg.getAttribute('aria-expanded') !== 'true';
      tg.setAttribute('aria-expanded', String(open));
      $(`#${tg.getAttribute('aria-controls')}`).hidden = !open;
    }
    const bb = e.target.closest('[data-bundle]');
    if (bb) {
      const ids = JSON.parse(bb.dataset.ids);
      boxes.forEach((b) => (b.checked = ids.includes(b.value)));
      render();
      announce(`${bb.textContent.trim()} bundle selected: ${ids.length} skills`);
    }
    if (e.target.closest('[data-clear]')) { boxes.forEach((b) => (b.checked = false)); render(); }
  });

  // Filter the tree
  const filter = $('#tree-filter', root);
  filter?.addEventListener('input', () => {
    const q = filter.value.trim().toLowerCase();
    let shown = 0;
    for (const li of $$('.dom', tree)) {
      const dText = li.dataset.text;
      let any = false;
      for (const k of $$('.kids > li', li)) {
        const hit = !q || k.dataset.text.includes(q) || dText.includes(q);
        k.hidden = !hit; if (hit) { any = true; shown++; }
      }
      li.hidden = !any;
      const tg = $('.toggle', li);
      const kids = $('.kids', li);
      if (!('open' in li.dataset)) li.dataset.open = String(!kids.hidden); // remember it, to put back when the filter is cleared
      const open = q ? any : li.dataset.open === 'true';
      tg.setAttribute('aria-expanded', String(open)); kids.hidden = !open;
      if (!q) delete li.dataset.open;
    }
    const fs = $('#filter-status', root);
    if (fs) fs.textContent = q ? `${shown} skill${shown === 1 ? '' : 's'} match` : '';
  });

  render();
  loadCatalog().then((c) => { catalog = c; render(); }).catch(() => {
    if (status) status.textContent = 'Could not load skills.json, so the outputs show the default (all skills). Reload to try again.';
  });
}

// Mobile: dropdown menu under the floating bar
const menuBtn = $('#menu'), navEl = $('#side');
if (menuBtn && navEl) {
  const set = (open) => {
    document.body.classList.toggle('menu-open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  };
  menuBtn.addEventListener('click', () => set(!document.body.classList.contains('menu-open')));
  navEl.addEventListener('click', (e) => { if (e.target.closest('a')) set(false); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && document.body.classList.contains('menu-open')) { set(false); menuBtn.focus(); } });
  document.addEventListener('click', (e) => { if (!e.target.closest('.top, .side')) set(false); });
  matchMedia('(min-width: 861px)').addEventListener('change', () => set(false));
}

// Search palette: the search button, or Cmd/Ctrl+K
const palette = $('#palette'), searchBtn = $('#search');
if (palette?.showModal) {
  const openPalette = () => { if (!palette.open) palette.showModal(); $('input', palette).focus(); };
  searchBtn?.addEventListener('click', (e) => { e.preventDefault(); openPalette(); });
  document.addEventListener('keydown', (e) => { if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); openPalette(); } });
  palette.addEventListener('click', (e) => { if (e.target === palette) palette.close(); });
}

// Code and tables that scroll sideways must be reachable with the keyboard
const markScrollers = () => $$('.prose pre, .tablewrap').forEach((el) => {
  if (el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 1) el.tabIndex = 0; else el.removeAttribute('tabindex');
});
markScrollers();
addEventListener('resize', markScrollers);
