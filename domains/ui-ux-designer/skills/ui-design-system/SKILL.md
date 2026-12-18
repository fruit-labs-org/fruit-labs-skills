---
name: ui-design-system
description: Builds or extends a production design system - design tokens in the W3C DTCG 2025.10 JSON format plus CSS variables, light and dark themes, accessible components, WCAG 2.2 AA checks, axe-core accessibility tests and Playwright visual regression tests across Chromium, Firefox and WebKit, docs and semantic versioning. Use when the user asks to "create a design system", "set up design tokens", "add dark mode", "make a component library", "theme our UI", "make components accessible", "add visual regression tests", or wants tokens shared with mobile apps (Flutter, React Native) or AI coding agents.
license: MIT
metadata:
  author: Fruit Labs
  domain: ui-ux-designer
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# UI design system: tokens, themes, components, tests

You get a design system that a team and an AI agent can both use without guessing: one source of truth in DTCG token files, generated CSS variables, light and dark themes, components with documented states, and automated proof that it meets WCAG 2.2 AA (axe-core in three browser engines) and does not drift visually (Playwright screenshots). The method comes from an open-source React system shipped this way, with token files for mobile and an MCP server so agents can query components.

## Intake

Ask only what changes the result. Defaults in bold let you proceed on "you decide".

1. **Stack?** Default: **React + TypeScript, plain CSS with custom properties** (no CSS-in-JS runtime). Other stacks consume the same CSS classes and variables.
2. **Starting point?** Existing brand colours/fonts, an existing component set, or nothing. Default: **audit what exists, keep brand hues, rebuild the scale**.
3. **Themes?** Default: **light + dark, following `prefers-color-scheme`, with a manual override** stored on `<html data-theme>`.
4. **First component set?** Default: **Button, Input, Select, Checkbox, Switch, Dialog, Toast, Tabs, Tooltip, Spinner, Card** (covers ~80% of app screens).
5. **Other consumers?** Mobile (Flutter, React Native), other web stacks, AI agents. Default: **web only now, but keep tokens platform-neutral** so mobile export is a build target, not a rewrite.
6. **Publish where?** Default: **private package + local docs site**; public release only after approval.

## Output levels

- `quick`: token file (primitives + light/dark semantic), generated `tokens.css`, contrast report.
- `standard` (default): quick + 6–11 components with all states, docs page per component, axe tests, screenshot tests, CHANGELOG.
- `detailed`: standard + theme builder or theme guide, RTL check, mobile token exports, migration notes.
- `expert`: detailed + governance (contribution rules, deprecation policy), MCP server or machine-readable component manifest for AI agents, release automation.
- Audience: `beginner` explains each layer; `pro` gives decisions and code only; `client-ready` adds a one-page overview with screenshots of both themes.

## Workflow

1. **Inventory.** Screenshot the existing UI. List every colour, font size, radius, shadow and spacing value in use (grep CSS for hex and px). Expect 30–80 colours; the goal is ~12 semantic colour roles per theme.
2. **Tokens in three layers** (copy `references/tokens-template.tokens.json`):
   - primitives: `color.brand.600`, `space.4`. Raw values, never used by components;
   - semantic: `theme.light.text.muted`, `theme.dark.surface.base`. Aliases like `"{color.neutral.600}"`;
   - component (in code): `--button-bg: var(--action-primary-bg)`.
   DTCG rules: `$value`, `$type` (inheritable from the group), `$description`, `$deprecated`, `$extensions`; colours are objects `{colorSpace, components, alpha?, hex?}`; dimensions `{value, unit}` with `px` or `rem`; files `.tokens` or `.tokens.json`.
3. **Check contrast before any component exists:**
   `python3 scripts/contrast_check.py --tokens tokens/tokens.tokens.json --pairs tokens/contrast-pairs.json`
   List every text-on-surface, control-border-on-surface and focus-ring-on-surface pair for both themes (`examples/contrast-pairs.json` shows the shape). Exit code 1 blocks the build.
4. **Generate CSS.** Build `tokens.css` from the JSON with a small script (read `hex` from each colour object) or Style Dictionary (v4+ reads DTCG `$value`/`$type`; its docs say 2025.10 is not fully supported yet, so check colour objects before relying on it). Shape:
   ```css
   :root, [data-theme="light"] { --surface-base: #ffffff; --text-default: #0f172a; color-scheme: light; }
   [data-theme="dark"] { --surface-base: #020617; --text-default: #f8fafc; color-scheme: dark; }
   @media (prefers-color-scheme: dark) { :root:not([data-theme]) { /* dark values */ } }
   ```
   Set the theme attribute in an inline `<head>` script before first paint to avoid a light flash.
5. **Components.** For each: anatomy, variants, sizes, and every state: default, hover, focus-visible, active, disabled, loading, error, empty. Rules in `references/components-and-theming.md`. Use native elements first (`<button>`, `<dialog>`, `<input type="checkbox">`), ARIA only where HTML has no element.
6. **House loading convention: spinners, not skeleton screens.** Show a spinner only after a ~300 ms delay (token `motion.duration.loading-delay`), keep it ≥ ~500 ms once shown to avoid flicker, wrap it in `role="status"` with a visually hidden label, and slow or stop rotation under `prefers-reduced-motion`. Reasoning and code in `references/loading-states.md`.
7. **Accessibility pass** against `references/wcag22-for-components.md`: contrast, focus visible and not obscured (2.4.11), targets ≥ 24×24 CSS px (2.5.8), no drag-only (2.5.7), labels, errors announced.
8. **Tests** (`references/testing-playwright.md`):
   - `npx playwright install chromium firefox webkit`
   - axe test per docs page: `new AxeBuilder({ page }).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']).analyze()` → expect zero violations, in all three engines.
   - Screenshot test per component page × theme: `await expect(page).toHaveScreenshot('button-dark.png')`. Baselines generated in one pinned environment (CI container), updated with `npx playwright test --update-snapshots` only after a human has looked at the diff.
9. **Docs.** One page per component: live demo, props table, do/don't, accessibility notes (keyboard map, ARIA), token list. Real copy, never lorem ipsum.
10. **Show locally, then publish.** Run the docs site on localhost, send screenshots of both themes, and get approval before publishing a package or deploying docs.
11. **Version.** Semver + `CHANGELOG.md` (Keep a Changelog). Before 1.0 a minor may break; say so in the README and list breaking changes under each version. Deprecate tokens with `$deprecated: "Use theme.*.text.muted"` for one minor before removal.
12. **Other consumers** (detailed/expert): export the same semantic tokens to Dart/TS files for Flutter/React Native; publish a machine-readable component manifest or MCP server (component list, props, usage examples) so coding agents stop inventing components.

## Quality bar

- [ ] Tokens validate as DTCG 2025.10 shape: every token has `$value`, colours are colour objects with `hex` fallback, no alias cycles.
- [ ] Components reference only semantic or component tokens; `grep -E '#[0-9a-fA-F]{3,8}' src/components` finds nothing.
- [ ] Text contrast ≥ 4.5:1, large text (≥ 24 px or ≥ 18.66 px bold) ≥ 3:1 (SC 1.4.3), in both themes.
- [ ] Control boundaries, icons and focus indicators ≥ 3:1 against adjacent colours (SC 1.4.11).
- [ ] Every interactive element has a visible `:focus-visible` style, and sticky headers never fully cover it (SC 2.4.11; use `scroll-padding-top`).
- [ ] Pointer targets ≥ 24×24 CSS px or spaced per the SC 2.5.8 exception; house default 40 px controls.
- [ ] Any drag interaction (sliders, reorder, resizers) has a click/keyboard alternative (SC 2.5.7).
- [ ] axe: zero violations for the WCAG A/AA tags in Chromium, Firefox and WebKit.
- [ ] Screenshot baselines exist for every component × theme and pass in CI.
- [ ] `prefers-reduced-motion` honoured; no animation needed to understand state.
- [ ] Loading uses the spinner pattern with delay, `role="status"` and label.
- [ ] Docs page per component, CHANGELOG entry per release, semver honoured.

## Common mistakes

- **Components use primitives** (`--blue-600`) so dark mode means editing 40 files. Fix: components read semantic tokens only; themes swap semantic values.
- **Dark theme = inverted light.** Pure black backgrounds and saturated brand colours vibrate and fail contrast. Use near-black surfaces (`#020617`-ish), lighter brand steps (400 instead of 600) and re-run the contrast check per theme.
- **"Muted" text that fails 4.5:1.** Greys like `#9ca3af` on white are ~2.5:1. Muted is a hierarchy choice, not a contrast exemption.
- **Removing outlines** (`outline: none`) for looks. Replace, never remove: `:focus-visible { outline: 2px solid var(--focus-ring); outline-offset: 2px; }`.
- **Trusting axe alone.** Automated rules catch a minority of WCAG issues; keyboard-walk every component and test one screen reader (VoiceOver or NVDA).
- **Flaky screenshots** from fonts loading late, animations, carets, dates and different host OS. Wait for `document.fonts.ready`, keep `animations: 'disabled'` (the default), mask dynamic regions, and generate baselines in the same container CI uses.
- **Updating snapshots blindly** to make CI green. Every baseline update needs a human-checked diff in the PR.
- **Skeleton screens in some places and spinners in others.** Pick one convention; this library's is spinners.
- **Breaking changes in a patch.** Renaming a token is breaking. Deprecate first.
- **Publishing before anyone saw it.** Always localhost preview + screenshots + approval first.

## Verify before done

Run and paste the output:
1. `python3 scripts/contrast_check.py --tokens <tokens> --pairs <pairs>` → `0 failing`.
2. `npx playwright test` (axe specs) → all pass in chromium, firefox, webkit.
3. `npx playwright test --grep @visual` (or your visual project) → pass; attach 2–4 screenshots, light and dark.
4. Keyboard walk: Tab through the docs page of each new component; note focus order and that nothing is hidden behind sticky UI.
5. `grep -rnE '#[0-9a-fA-F]{3,8}\b' src/components` → empty.
6. CHANGELOG has the new version and lists any breaking change.

## Handover

- `tokens/*.tokens.json` (source), `tokens.css` (generated), optional mobile exports.
- Components with docs pages; `CHANGELOG.md`; README with install, theming and versioning policy.
- `e2e/` axe + screenshot specs and baselines; CI command list.
- Contrast report output and a short "how to add a component" checklist.

## Examples

1. "Set up design tokens and a dark mode for our React app." → three-layer DTCG token file, `tokens.css` with `data-theme`, contrast report passing for both themes, migration list of hard-coded colours.
2. "Build an accessible Button, Input and Dialog with docs and tests." → components with all states, docs pages, axe specs green in 3 engines, screenshot baselines light/dark.
3. "Our designers use Penpot and devs use CSS; keep them in sync." → DTCG JSON as the shared source (Penpot imports/exports DTCG), a build step to CSS, and a rule that token changes go through PRs.
4. "Add visual regression tests to our component library." → Playwright config with pinned container, one spec per component × theme, masking rules, update workflow.
5. "Make our design system usable by AI coding agents." → component manifest (names, props, examples, do/don't) served via MCP or a JSON file referenced in the repo's agent rules.

## References

- `references/tokens-template.tokens.json`: starter DTCG token file (primitives, light, dark, space, radius, type, motion). Copy at step 2.
- `examples/contrast-pairs.json`: the pairs file shape for `scripts/contrast_check.py`.
- `references/components-and-theming.md`: component anatomy, states, theming CSS, naming. Read at steps 4–5.
- `references/loading-states.md`: spinner convention, code, a11y. Read when any async UI is built.
- `references/wcag22-for-components.md`: WCAG 2.2 AA checklist per component, the 2.2 additions. Read at step 7.
- `references/testing-playwright.md`: axe and screenshot specs, config, CI tips. Read at step 8.
- `references/versioning-and-docs.md`: semver, changelog, deprecation, docs page template, agent access. Read at steps 9–12.
- `references/sources.md`: specs and docs behind every number here.
