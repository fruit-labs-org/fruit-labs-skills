---
name: chrome-extension-mv3
description: Builds a Chrome extension on Manifest V3 and gets it through Chrome Web Store review. Covers the service worker lifecycle, content scripts, popup/side panel, chrome.storage, declarativeNetRequest, offscreen documents, least-privilege permissions, the no-remote-code rule, single purpose, privacy practices fields and listing assets, plus Edge and Firefox ports. Use it when the user asks for a "Chrome extension", "browser extension", "MV3 migration", "add-on", a fix for a store rejection, or to publish to the Chrome Web Store.
license: MIT
metadata:
  author: Fruit Labs
  domain: software-solutions
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Chrome extension (Manifest V3)

You get a packaged MV3 extension that loads unpacked with zero console errors, asks for the fewest permissions that do the job, contains all its code in the package, and ships with a complete store listing (single-purpose statement, permission justifications, privacy practices, privacy policy). The bar: Chrome Web Store Program Policies and the MV3 platform rules — a reviewer has nothing to reject.

## Intake

1. **The single purpose**, in one sentence. Default: write it from the request; anything that doesn't serve it is cut (policy: one narrow purpose).
2. **Where does it act?** All sites, a list of domains, or only when clicked? Default: only on click (`activeTab` + `scripting`), no host permissions.
3. **UI surface:** popup, side panel, options page, in-page UI, or none? Default: popup + options page.
4. **Data:** does it read page content, send anything to a server, or need sign-in? Default: local only (`chrome.storage.local`), no network.
5. **Targets:** Chrome only, or also Edge / Firefox / Safari? Default: Chrome + Edge (same package); Firefox as a separate build if asked.
6. **Monetisation:** free, paid features via own backend? Default: free. (Chrome Web Store payments were retired; use your own billing.)

## Output levels

- **quick:** manifest + one feature, loads unpacked, no build tooling.
- **standard (default):** TypeScript + Vite (or plain ES modules), service worker, content script, popup, options, storage, i18n `_locales/en`, icons, `mv3_lint.py` clean, store listing text.
- **detailed:** standard + unit tests (Vitest) and E2E (Puppeteer/Playwright loading the unpacked build), Edge listing, privacy policy page, versioned zip per release.
- **expert:** detailed + Firefox/Safari builds from one codebase, CI that builds and lints the zip, staged rollout plan, permission-change upgrade path, telemetry with opt-in.
- **Audience:** `beginner` = comments on every API and why it's async; `pro` = minimal; `client-ready` = listing copy, screenshots plan, policy page.

## Workflow

1. **Manifest first** (`manifest.json`):
   ```json
   {
     "manifest_version": 3,
     "name": "__MSG_name__", "description": "__MSG_desc__", "default_locale": "en",
     "version": "1.0.0",
     "action": { "default_popup": "popup.html" },
     "background": { "service_worker": "sw.js", "type": "module" },
     "permissions": ["storage", "activeTab", "scripting"],
     "icons": { "16": "icons/16.png", "32": "icons/32.png", "48": "icons/48.png", "128": "icons/128.png" },
     "minimum_chrome_version": "120"
   }
   ```
   Description ≤132 chars. Add `host_permissions` only for fixed domains you truly need; put the rest in `optional_host_permissions` and request at runtime with `chrome.permissions.request()` from a user gesture.
2. **Service worker rules** (see `references/mv3-platform.md`):
   - Register every listener **synchronously at top level** — not inside a promise or `onInstalled` — or events that wake the worker are missed.
   - No state in globals; the worker stops after ~30 s idle (and a single event may not run >5 min). Persist to `chrome.storage.local` / `.session`.
   - Timers: `chrome.alarms` (min period 30 s, Chrome 120+), not `setInterval`.
   - No DOM: for DOMParser/audio/clipboard use an offscreen document (`chrome.offscreen.createDocument`, one at a time).
3. **Content scripts:** prefer programmatic `chrome.scripting.executeScript` on click over static `matches`. Run in the isolated world; talk via `chrome.runtime.sendMessage`. Never inject page-provided HTML with `innerHTML` — use `textContent` or DOM APIs.
4. **Network blocking/modifying:** `declarativeNetRequest` rules (static rulesets in the package, dynamic/session rules at runtime). `webRequestBlocking` is enterprise-only in MV3.
5. **No remotely hosted code.** All JS/Wasm ships in the zip. Remote *data* (JSON, config) is fine; remote code — `<script src=https://…>`, `import('https://…')`, `eval` of fetched text — is a policy violation and blocked by the MV3 CSP. Third-party code in sandboxed pages/iframes has separate rules; avoid unless needed.
6. **Build:** bundle with Vite/esbuild/webpack to plain files; keep source maps out of the store zip or keep them non-obfuscated (obfuscation is prohibited; minification is allowed).
7. **Lint:** `python3 scripts/mv3_lint.py dist/` → 0 errors. Load `dist/` in `chrome://extensions` (Developer mode → Load unpacked), click *Errors*, open *Inspect views: service worker*; test after clicking **stop** on the worker to prove state survives restarts.
8. **Store listing** (Developer Dashboard, see `references/store-review.md`):
   - Single purpose description; justification for each permission and host permission.
   - Privacy practices tab: data types collected, certify limited use, privacy policy URL (required if any user data is handled).
   - Assets: 128×128 icon, at least one 1280×800 (or 640×400) screenshot, optional 440×280 small promo tile.
   - Zip `dist/` (manifest at zip root): `cd dist && zip -r ../ext-1.0.0.zip .`
9. **Release:** submit for review; use *deferred publishing* if launch timing matters. Bump `version` on every upload. Adding permissions in an update disables the extension for users until they accept — avoid or move to optional.
10. **Ports:** Edge = same zip in Partner Center. Firefox = MV3 with `background.scripts` (event page, no service worker) and `browser_specific_settings.gecko.id`; use the `browser.*` promise API or `webextension-polyfill`. Safari = `xcrun safari-web-extension-converter` (needs Xcode, Apple developer account).

## Quality bar

- [ ] `manifest_version: 3`; `mv3_lint.py` reports 0 errors.
- [ ] Single purpose stated; every feature serves it (Program Policies: quality guidelines).
- [ ] Each permission is used in code and justified in the dashboard; no `<all_urls>` unless the purpose needs every site.
- [ ] No remotely hosted code; no obfuscation; CSP not relaxed beyond `'self' 'wasm-unsafe-eval'`.
- [ ] Data handling matches the privacy practices disclosure and the privacy policy (User Data Policy, Limited Use).
- [ ] Survives a service-worker stop/restart with no lost state.
- [ ] No console errors on install, update, and on the target pages.
- [ ] Popup/options meet WCAG 2.2 AA: keyboard reachable, visible focus, 4.5:1 contrast, labels.
- [ ] Network calls only over HTTPS; secrets not shipped in the package (anything in the zip is public).
- [ ] Listing assets at exact sizes; description doesn't keyword-stuff or impersonate.

## Common mistakes

- **Listeners registered after an `await`.** The worker wakes, finds no listener, the event is lost; looks like "works only sometimes". Fix: top-level registration.
- **Global variables as state.** Lost when the worker sleeps. Fix: `chrome.storage.session` for ephemeral, `.local` for persistent.
- **Requesting `tabs` just to get the active tab's URL.** `activeTab` gives URL access after the user clicks. Fix: drop `tabs`.
- **`<all_urls>` content script** for a feature used on one site — triggers in-depth review and the scary install warning. Fix: specific `matches` or on-click injection.
- **Loading an analytics or SDK script from a CDN.** Rejected as remote code. Fix: bundle it or use the Measurement Protocol via `fetch`.
- **API keys in the extension.** Anyone can unzip it. Fix: proxy through your own backend with per-user auth.
- **Messaging without `return true`** in an `onMessage` listener that answers asynchronously — the port closes. Fix: return `true` or use the promise form.
- **Privacy tab says "no data collected"** while the code sends page URLs to a server: a policy violation and a common takedown reason. Fix: disclose truthfully and get consent.
- **Silent permission increase in an update** disables the extension for every user. Fix: use optional permissions.

## Verify before done

1. `python3 scripts/mv3_lint.py dist/` — show output (0 errors).
2. Load unpacked; screenshot `chrome://extensions` with no *Errors* button.
3. In the service worker inspector, click *stop*, then trigger each feature — still works.
4. Run tests (`npm test`, E2E if present) and show results.
5. `unzip -l ext-<v>.zip | head` — `manifest.json` at root, no `.map`/`.env`/`node_modules`.
6. Re-read the listing: every permission has a justification sentence; privacy answers match the code (grep for `fetch(` and list endpoints).

## Handover

- `ext-<version>.zip`, source repo with `README.md` (build, load unpacked, release steps).
- Listing pack: name, short and long description, single-purpose text, permission justifications, privacy practices answers, privacy policy page, screenshots, icon.
- `CHANGELOG.md`; test report; `mv3_lint.py` output.

## Examples

1. "Make a Chrome extension that summarises the current page when I click the icon." → `activeTab` + `scripting`, text extracted on click, sent to the user's own backend (key server-side), side panel UI, privacy disclosure for page content.
2. "Migrate our MV2 extension to Manifest V3." → background page → service worker with storage-backed state, `webRequestBlocking` → `declarativeNetRequest`, CSP object, `chrome.action`, test plan for restart behaviour.
3. "Chrome Web Store rejected us for 'excessive permissions' — fix it." → permission audit mapping each API call to a permission, removals, optional permissions flow, new justifications text.
4. "Ship the same extension to Firefox and Edge." → build targets, Firefox `gecko.id` and event page, Edge Partner Center steps.

## References

- `references/mv3-platform.md` — lifecycle, storage, messaging, DNR, offscreen; read while coding.
- `references/store-review.md` — policies, listing fields, rejection codes and fixes; read before submitting.
- `scripts/mv3_lint.py` — read-only manifest/code linter; run before every upload.
- `references/sources.md` — URLs for every rule above.
