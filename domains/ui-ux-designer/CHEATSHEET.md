# UI/UX designer cheatsheet

## House rules
- Real fonts and real copy in every client preview. No lorem ipsum (`grep -ri lorem` must be empty).
- Preview on localhost, send screenshots (390 px + 1440 px), get approval, then publish/deploy.
- Loading = spinner, shown after ~300 ms, kept ≥ ~500 ms, inside `role="status"`, slowed under `prefers-reduced-motion`. No skeleton screens.
- Hero/ad visuals: simple, elegant, one idea per frame; thin titles, right-aligned when the visual sits left.
- One primary action per screen.

## Research and flows
- Tie research to a decision. 5–8 interviews per segment; 5 users per usability round.
- Ask about the last time they did it, never "would you…?".
- Insights carry evidence counts (n/N) and a quote. Behaviour beats opinion.
- JTBD: "When <situation>, I want to <motivation>, so I can <outcome>."
- Every user flow: entry, success end, errors, exits. Mermaid `flowchart TD`.

## Prototypes
- Low-fi (structure) → mid-fi (real copy, real font, greyscale + 1 accent) → clickable.
- Happy path + error + empty + loading states. No dead ends.
- Coded prototype: `python3 -m http.server 8080`; screenshot headless Chrome `--window-size=390,844 --screenshot`.

## WCAG 2.2 AA numbers
- Text contrast 4.5:1; large text (≥ 24 px or ≥ 18.66 px bold) 3:1 (1.4.3).
- UI components, icons, focus ring 3:1 (1.4.11).
- Targets ≥ 24×24 CSS px or spaced (2.5.8). House: 40 px controls, 44 px touch CTAs.
- New in 2.2: 2.4.11 Focus Not Obscured (AA), 2.5.7 Dragging Movements (AA), 2.5.8 Target Size (AA), 3.2.6 Consistent Help (A), 3.3.7 Redundant Entry (A), 3.3.8 Accessible Authentication (AA). 4.1.1 Parsing removed.
- Sticky header? `scroll-padding-top` so focus is never hidden.
- Never block paste in password/OTP fields.
- Reflow at 320 CSS px; zoom 200%.

## Design tokens (DTCG 2025.10, stable CG report, not a W3C Recommendation)
- Keys: `$value`, `$type`, `$description`, `$deprecated`, `$extensions`. Alias: `"{color.brand.600}"`.
- Colour: `{"colorSpace":"srgb","components":[r,g,b],"alpha":1,"hex":"#rrggbb"}`. Dimension: `{"value":16,"unit":"px"}`.
- Files `.tokens` / `.tokens.json`. Layers: primitives → semantic (light/dark) → component.
- Check pairs: `python3 contrast_check.py --tokens t.tokens.json --pairs pairs.json` (exit 1 = fail).

## Tests
- `npm i -D @playwright/test @axe-core/playwright` · `npx playwright install chromium firefox webkit`
- axe: `new AxeBuilder({ page }).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']).analyze()` → `violations` = `[]`.
- Visual: `await expect(locator).toHaveScreenshot('name.png')`; defaults animations disabled, caret hidden, threshold 0.2.
- Update baselines only after reviewing diffs: `npx playwright test --update-snapshots` (modes all/changed/missing/none), in the same OS/container as CI.
- axe ≠ accessible: always keyboard walk + one screen reader pass.

## Core Web Vitals (p75, mobile and desktop separately)
- LCP ≤ 2.5 s good, > 4.0 s poor.
- INP ≤ 200 ms good, > 500 ms poor.
- CLS ≤ 0.1 good, > 0.25 poor.
- Hero image: `<img fetchpriority="high" width height>`, never lazy. Preload 1–2 font files, `font-display: swap`.

## Landing pages
- Headline = outcome + category, ≤ 10 words. CTA = verb + outcome.
- Only real, permitted proof. No fake timers or counts.
- Fewest form fields; labels above; `autocomplete`; inline errors.
- Events: `cta_click`, `form_start`, `form_error` (field name only), `generate_lead`/`sign_up` on confirmed success. No personal data in events.
- A/B sample per variant ≈ 16·p(1−p)/δ². Full weeks, no peeking.

## Audits
- Nielsen's 10 heuristics; severity 0 none · 1 cosmetic · 2 minor · 3 major · 4 catastrophe.
- Every finding: screen, heuristic/SC, evidence screenshot, severity, specific fix, effort.
- 3–5 independent evaluators for important products; average severities.
- Lead with severity 3–4 and quick wins; list what works.

## Design system release
- Semver + CHANGELOG; before 1.0 a minor may break: say so.
- Deprecate (`$deprecated`) for one release before removing.
- Ship tokens for other platforms from the same source; give AI agents a component manifest or MCP server.
