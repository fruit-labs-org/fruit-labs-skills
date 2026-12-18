# Coded prototype (HTML/CSS/JS)

Why coded: an AI agent can build, run and screenshot it end to end; it tests real typing, validation, focus and responsive layout; it becomes a reference for developers. Trade-off: slower to restyle wholesale than a design tool, and non-designers can't comment inline.

## Structure
```
prototype/
  index.html          # all screens as <section data-screen="id">, or one file per screen
  styles.css          # optional split; keep tokens as CSS variables at the top
  data.js             # realistic fake data (no real customer data)
  fonts/              # client web font files if licensed for web use; else link the provider
  screenshots/
  flow.md             # Mermaid flow map
```
Start from `examples/clickable-prototype.html`. Patterns it already has:
- Hash routing: `href="#details"` + `hashchange` → show one section; back button works for free.
- Focus moves to the new screen's `<h1 tabindex="-1">` on navigation, so keyboard and screen reader users know the screen changed.
- `document.title` updates per screen.
- Form validation with `aria-invalid` and a linked error message.
- Spinner shown only after 300 ms, in a `role="status"` container.
- `prefers-color-scheme` dark tokens, `prefers-reduced-motion`.
- `scroll-padding-top` for the sticky header (WCAG 2.4.11).
- `console.log('[proto] screen_view', id)`: stand-in for analytics; also proves the click path in tests.

## Fonts
```html
<link rel="preload" href="fonts/Brand-Regular.woff2" as="font" type="font/woff2" crossorigin>
<style>
  @font-face { font-family: "Brand"; src: url("fonts/Brand-Regular.woff2") format("woff2"); font-display: swap; }
  :root { font-family: "Brand", system-ui, sans-serif; }
</style>
```
Check the font licence allows web embedding before copying files in. If it doesn't, use the provider's hosted link or a close open-licence match and say so.

## Run and capture
```bash
cd prototype && python3 -m http.server 8080          # http://localhost:8080/
# headless screenshots with an installed Chrome (path differs per OS)
"<chrome>" --headless=new --window-size=390,844  --screenshot=screenshots/home-390.png  "http://localhost:8080/#home"
"<chrome>" --headless=new --window-size=1440,900 --screenshot=screenshots/home-1440.png "http://localhost:8080/#home"
```
If the project already has Playwright, a click-through test is better proof:
```ts
test('book a repair end to end', async ({ page }) => {
  await page.goto('/');
  await page.getByRole('link', { name: 'Book a repair' }).click();
  await page.getByLabel('Phone model').fill('Pixel 8');
  await page.getByRole('button', { name: 'Continue' }).click();
  await page.getByRole('button', { name: 'Confirm booking' }).click();
  await expect(page.getByRole('heading', { name: "You're booked" })).toBeVisible();
});
```

## Keep it a prototype
- Banner or title text "prototype"; no real payments, no real accounts, no real customer data.
- Fake latency with `setTimeout` (300–1500 ms) to make loading states visible.
- Don't over-engineer: no framework unless the team's production stack is React and the prototype will seed real components.
