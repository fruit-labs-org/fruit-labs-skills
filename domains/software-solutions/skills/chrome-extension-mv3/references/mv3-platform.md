# MV3 platform reference

## Service worker lifecycle (Chrome docs)
- Terminates after **30 s of inactivity**; any event or extension API call resets the timer (Chrome 110+: pending events prevent idle timeout).
- Terminates if **one request/event takes >5 min**, or a `fetch()` takes >30 s to respond.
- Chrome 116+: an active WebSocket or `connectNative()` port extends lifetime. Don't keep it alive artificially for no user benefit.
- Globals vanish on termination → store state.

| Storage | Survives restart | Survives browser restart | Content script access | Quota |
|---|---|---|---|---|
| `chrome.storage.session` | yes | no | only if `setAccessLevel` allows | ~10 MB |
| `chrome.storage.local` | yes | yes | yes | ~10 MB (`unlimitedStorage` lifts) |
| `chrome.storage.sync` | yes | yes, synced | yes | ~100 KB total, 8 KB/item |
| IndexedDB | yes | yes | no (extension origin only) | large |

## Listener pattern
```js
// sw.js — top level, synchronous
chrome.runtime.onInstalled.addListener(({ reason }) => { if (reason === 'install') chrome.storage.local.set({ enabled: true }); });
chrome.action.onClicked.addListener(async (tab) => {
  await chrome.scripting.executeScript({ target: { tabId: tab.id }, files: ['content.js'] });
});
chrome.runtime.onMessage.addListener((msg, sender, sendResponse) => {
  handle(msg).then(sendResponse);
  return true; // keep channel open for async reply
});
chrome.alarms.onAlarm.addListener((a) => { if (a.name === 'sync') doSync(); });
```
(`action.onClicked` does not fire if a `default_popup` is set.)

## Choosing a surface
- **Popup:** quick actions; closes on blur, so don't keep work in it.
- **Side panel** (`sidePanel` permission): persistent UI next to the page.
- **Options page:** settings (`options_ui` with `open_in_tab`).
- **Offscreen document:** DOM APIs, audio playback, clipboard, DOMParser — one per extension, declare a `reason`.
- **Content script UI:** use Shadow DOM to isolate styles from the page.

## declarativeNetRequest
- Static rulesets in `declarative_net_request.rule_resources`; dynamic and session rules via `updateDynamicRules` / `updateSessionRules`.
- Rule limits are published as API constants (e.g. `GUARANTEED_MINIMUM_STATIC_RULES`, `MAX_NUMBER_OF_DYNAMIC_RULES`); read them from the API page for the current Chrome version instead of hard-coding.
- `declarativeNetRequestWithHostAccess` avoids the broad install warning when host permissions already cover the sites.

## CSP
- Default `extension_pages`: `script-src 'self' 'wasm-unsafe-eval'; object-src 'self';` — you may tighten, not loosen to remote hosts or `unsafe-eval`.
- `sandbox` pages can use `eval` but have no extension API access; talk via `postMessage`.

## Permissions warnings to avoid
`<all_urls>` / `*://*/*` ("Read and change all your data on all websites"), `tabs` ("Read your browsing history"), `history`, `cookies`, `debugger`, `management`, `nativeMessaging`. Use `activeTab`, specific hosts, and `optional_permissions`.

## Firefox differences
- MV3 background is `"background": { "scripts": ["bg.js"] }` (event page). You can list both `service_worker` and `scripts`; each browser uses what it supports — test both.
- `browser_specific_settings.gecko.id` required for signing.
- New extensions since 3 Nov 2025 must declare `browser_specific_settings.gecko.data_collection_permissions` (use `{"required": ["none"]}` if nothing is collected).
- Host permissions in Firefox MV3 are optional by default; prompt the user.
