# Analytics and consent

## Pick the tool

- **Cookieless (default):** Plausible, Umami (self-hostable), Cloudflare Web Analytics. Page views, referrers, goals. No personal identifiers stored in the browser, so consent banners are often not needed for them alone — the client confirms with their adviser.
- **GA4:** needed for Google Ads conversion import, audiences, or a client who insists. Requires consent handling for EEA/UK visitors.

## Consent Mode v2 (GA4 / Google Ads)

Place before any Google tag:

```html
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('consent', 'default', {
    ad_storage: 'denied', analytics_storage: 'denied',
    ad_user_data: 'denied', ad_personalization: 'denied',
    wait_for_update: 500
  });
</script>
<!-- then the Google tag (gtag.js) -->
```

On "Accept": `gtag('consent','update',{ad_storage:'granted',analytics_storage:'granted',ad_user_data:'granted',ad_personalization:'granted'})`. Store the choice (first-party cookie/localStorage) and re-apply on each page. Offer granular choices (analytics vs ads) and a way to change them later (footer link "Cookie settings").

Facts (Google): for EEA users, consent signals must be shared for measurement, ad personalisation and remarketing; both `ad_user_data` and `ad_personalization` must be granted for personalised advertising. A certified CMP is required by Google for some ad products in the EEA/UK — check current Google requirements if Ads is in scope.

Banner UX rules: reject as easy as accept, no pre-ticked boxes, no dark patterns, banner must not cover focusable content without being reachable by keyboard.

## Event plan (keep it tiny)

| Event | When | Notes |
|---|---|---|
| `generate_lead` | Form success response | Not on button click |
| `click_to_call` | `tel:` link click | Mobile only matters |
| `click_directions` | Maps link click | |

Mark `generate_lead` as a key event (GA4) or goal (Plausible).

## Verify

- DevTools → Application → Cookies: no `_ga*` before accepting.
- GA4 DebugView / Tag Assistant shows consent state `denied` then `granted`.
- Network tab: no requests to ad domains before consent.

This is a technical checklist. Privacy-law compliance must be confirmed by a qualified professional for the client's jurisdictions.
