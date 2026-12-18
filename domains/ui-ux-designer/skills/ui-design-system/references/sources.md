# Sources (checked 2026-12-18)

## Design tokens
- DTCG 2025.10 first stable version announcement (28 Oct 2025): https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/
- Design Tokens Technical Reports 2025.10 (Format, Color, Resolver): https://www.designtokens.org/TR/2025.10/
- Format Module 2025.10 (`$value`, `$type`, aliases, `.tokens` extension, `application/design-tokens+json`): https://www.designtokens.org/TR/2025.10/format/
- Color Module 2025.10 (`colorSpace`, `components`, `alpha`, `hex`): https://www.designtokens.org/TR/2025.10/color/
- Final CG report: https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/
- Status note: a W3C Community Group report, **not** a W3C Recommendation; the group calls 2025.10 stable.
- Penpot design tokens (DTCG import/export, sets and themes): https://help.penpot.app/user-guide/design-tokens/

## Accessibility
- WCAG 2.2 (W3C Recommendation, edition 12 Dec 2024): https://www.w3.org/TR/WCAG22/
- Understanding 2.4.11 Focus Not Obscured (Minimum), incl. F110 and C43 scroll-padding: https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html
- Understanding 2.5.8 Target Size (Minimum): https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
- What's new in WCAG 2.2: https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/
- WAI-ARIA Authoring Practices Guide (patterns): https://www.w3.org/WAI/ARIA/apg/patterns/
- Contrast ratio and relative luminance definitions (used by `scripts/contrast_check.py`): https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio

## Testing
- axe-core API and tags (`wcag2a`, `wcag2aa`, `wcag21a`, `wcag21aa`, `wcag22aa`, `best-practice`): https://github.com/dequelabs/axe-core/blob/develop/doc/API.md
- axe target-size rule (axe-core 4.10): https://dequeuniversity.com/rules/axe/4.10/target-size
- Playwright accessibility testing with `@axe-core/playwright`: https://playwright.dev/docs/accessibility-testing
- Playwright visual comparisons: https://playwright.dev/docs/test-snapshots
- `toHaveScreenshot` options and defaults: https://playwright.dev/docs/api/class-pageassertions#page-assertions-to-have-screenshot-1
- Playwright CLI (`--update-snapshots` modes): https://playwright.dev/docs/test-cli

## Versioning and docs
- Semantic Versioning 2.0.0: https://semver.org/
- Keep a Changelog: https://keepachangelog.com/en/1.1.0/
- Style Dictionary DTCG support (first-class since v4; 2025.10 not fully supported yet, v5 in progress): https://styledictionary.com/info/dtcg/

## Platform sizing references
- Apple HIG, layout/hit targets: https://developer.apple.com/design/human-interface-guidelines/layout
- Material 3 accessibility (touch targets): https://m3.material.io/foundations/designing/structure

## Proven practice (anonymised)
- An open-source React design system shipped with DTCG-style tokens (CSS + JSON), light/dark themes, axe tests in Chromium/Firefox/WebKit via Playwright, Playwright screenshot tests, mobile token files (Flutter/React Native), an MCP server for AI agents, semver with changelog (minor may break before 1.0), spinner loading convention, and localhost preview + approval before publishing.
