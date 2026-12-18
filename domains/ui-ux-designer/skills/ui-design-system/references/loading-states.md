# Loading states: the spinner convention

**House rule: spinners, not skeleton screens.** One loading pattern everywhere.

## Why spinners here
- **One pattern, zero drift.** Skeletons must mirror each screen's layout; every layout change silently breaks them, and they end up mismatched (wrong number of rows, wrong heights), causing layout shift when the real content arrives.
- **Cheaper to build and test.** One component with one screenshot baseline instead of a skeleton per view.
- **Honest.** A skeleton promises a shape the data may not have (empty lists, errors). A spinner promises only "working".
- **Works for every async case**: page, panel, button, table refresh, file upload.

Trade-off you accept: perceived speed on long content-heavy loads can feel slower than a skeleton. Mitigate with the delay rule, inline spinners scoped to the region that's loading, and keeping old content visible while refreshing.

## Timing rules
- **Delay ~300 ms before showing.** Most responses land sooner; showing a spinner for 80 ms reads as a flicker.
- **Once shown, keep it ≥ ~500 ms** so it doesn't blink.
- **After ~10 s, add text** ("Still working…") and, where possible, a cancel action.
- Refreshing existing data: keep the old content, dim it slightly, put a small spinner in the header. Don't blank the screen.

## Accessibility
- Wrap in a live region: `role="status"` (implicit `aria-live="polite"`), with visually hidden text "Loading <thing>".
- Mark the region being replaced `aria-busy="true"`; set it back to `false` when done.
- Announce completion only if it isn't obvious (e.g. "12 results loaded").
- `prefers-reduced-motion: reduce` → slow the rotation a lot or replace with a pulsing dot / static icon plus text. State must not depend on animation.
- Spinner stroke vs background ≥ 3:1 (SC 1.4.11).
- Button loading: keep the button focusable, set `aria-disabled="true"` while busy, keep its accessible name.

## Reference implementation (framework-free)
```html
<!-- the role="status" container stays in the DOM; only its content changes -->
<div class="spinner-wrap" role="status"></div>
<template id="spinner-tpl">
  <span class="spinner" aria-hidden="true"></span>
  <span class="visually-hidden">Loading orders</span>
</template>
```
```css
.spinner { width: 20px; height: 20px; border-radius: 50%;
  border: 2px solid color-mix(in srgb, var(--text-default) 20%, transparent);
  border-top-color: var(--action-primary-bg); animation: spin 0.8s linear infinite; }
@keyframes spin { to { transform: rotate(360deg); } }
@media (prefers-reduced-motion: reduce) { .spinner { animation-duration: 2.4s; } }
.visually-hidden { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
```
```js
// show after 300 ms, keep at least 500 ms once visible
// status = the always-present role="status" element; tpl = the <template>
function withSpinner(status, tpl, promise, delay = 300, minShow = 500) {
  let shownAt = 0;
  const t = setTimeout(() => {
    status.replaceChildren(tpl.content.cloneNode(true));
    shownAt = performance.now();
  }, delay);
  return promise.finally(async () => {
    clearTimeout(t);
    if (shownAt) {
      const left = minShow - (performance.now() - shownAt);
      if (left > 0) await new Promise(r => setTimeout(r, left));
      status.replaceChildren();
    }
  });
}
```
Why the container stays: some screen readers don't announce content added to a live region that was inserted (or un-hidden) at the same moment. Keep the `role="status"` element in the DOM from page load and change only its content.

## Screenshot tests
Spinners animate; Playwright's `toHaveScreenshot` disables CSS animations by default (`animations: 'disabled'`), so the frame is stable. Test the spinner component once, not on every page.
