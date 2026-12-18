---
name: ux-wireframe-to-prototype
description: Turns an idea, sketch, user flow or brief into wireframes and then a clickable prototype - low-fi to mid-fi to clickable - either as a coded HTML/CSS/JS prototype the agent builds and runs on localhost, or as a Figma or Penpot prototype with flows, overlays and interactive components, plus a usability test script. Use when the user says "wireframe this", "make a clickable prototype", "mock up the screens", "prototype the onboarding", "turn this flow into screens", "I need something to test with users", or wants a clickable demo to show a client before building.
license: MIT
metadata:
  author: Fruit Labs
  domain: ui-ux-designer
  level: proven
  version: 1.0.0
  last_verified: 2026-12-18
---

# Wireframes to a clickable prototype

You get screens that answer one question at a time: does the structure work (low-fi), does the layout and content work (mid-fi), does the flow work when someone clicks through it (clickable). The prototype runs locally, uses the client's real fonts and real copy, covers the happy path plus the main error and empty states, and comes with a usability test script so it can be tested with 5 people the same week.

## Intake

1. **Which flow and which task?** One prototype = one or two core tasks. Default: **the task that earns or loses money/users first** (sign-up, checkout, booking).
2. **Medium?** Default: **coded HTML/CSS/JS** (an AI can build, run and screenshot it; it tests real text input). Use **Figma** when the team lives there or needs comments from non-technical stakeholders; **Penpot** when they need open source/self-hosted or DTCG tokens.
3. **Device first?** Default: **mobile 390×844 first**, then desktop 1440 wide.
4. **Fidelity to stop at?** Default: **mid-fi clickable** (real copy, real font, greyscale + one accent). Hi-fi only if brand/visual is what's being tested.
5. **Real content available?** Brand font, logo, real copy, real product data. Default: **ask for them now; draft realistic copy yourself** if missing. Never lorem ipsum in anything a client sees.
6. **Will it be tested with users?** Default: **yes, 5 participants**, moderated, 30 min.

## Output levels

- `quick`: low-fi wireframes (boxes + real headings) for the core flow, as one HTML file or a Figma/Penpot page.
- `standard` (default): mid-fi clickable prototype of 5–10 screens incl. one error and one empty state, flow map, screenshots, test script.
- `detailed`: standard + desktop and mobile, form validation, loading states, analytics event stubs, annotated hand-off notes.
- `expert`: detailed + two variants of the riskiest screen for comparison testing, findings synthesis template, design-token-ready styles.
- Audience: `beginner` explains why each fidelity step exists; `pro` delivers files and decisions; `client-ready` adds a short walkthrough video or annotated screenshots and a clear "this is a prototype" banner.

## Workflow

1. **Frame the test.** Write the 1–2 tasks and what success looks like ("user books a slot in < 2 min without help"). Pull the flow from `ux-research-user-flows` output if it exists.
2. **Flow map first** (Mermaid in `flow.md`): every screen, decision and exit. Count screens; if > 12, cut scope.
3. **Low-fi (30–60 min).** Content hierarchy only: real headline, real button labels, boxes for images. Greyscale, one font size scale. Decide navigation and what lives above the fold. Review it before adding any style. Fidelity guide: `references/fidelity-guide.md`.
4. **Mid-fi.** Real font (load the client's web font or the closest licensed match), real copy, spacing on a 4/8 px grid, one accent colour for primary actions, actual form fields. Add the main error state, empty state and loading (spinner after ~300 ms, never skeletons; see `ui-design-system`).
5. **Make it clickable.**
   - Coded: copy `examples/clickable-prototype.html` (single file, hash routes, focus moves to each screen heading, validation, spinner). Run `python3 -m http.server 8080` in its folder and open `http://localhost:8080/<file>.html`. Details: `references/coded-prototype.md`.
   - Figma/Penpot: one flow per task with a named starting point; interactions and overlays; see `references/figma-penpot-prototyping.md`.
6. **Self-test the click path.** Walk every path with mouse and with keyboard only (Tab/Enter/Esc). No dead ends: every screen has a way forward and back. Screenshot each screen at 390 px and 1440 px (headless Chrome: `"<chrome>" --headless=new --window-size=390,844 --screenshot=out.png <url>`).
7. **Show locally, get approval.** Send the localhost link or screenshots plus a 3-line summary of decisions. Don't deploy or share a public link until the client approves.
8. **Usability test.** Fill in `references/usability-test-script.md`: 5 participants, think-aloud, task scenarios without UI words, success/time/errors per task. Iterate between sessions only for show-stoppers.
9. **Synthesis.** Table: issue, how many of 5 hit it, severity 0–4, fix. Update the prototype; note which decisions are now validated.

## Quality bar

- [ ] Every screen in the flow map exists and is reachable; no dead ends (click test passes).
- [ ] Real copy and real fonts on every client-facing screen; zero lorem ipsum (`grep -ri lorem` empty).
- [ ] Happy path + at least one error state + one empty state + loading state.
- [ ] Primary action is visually unique per screen; one primary button per view.
- [ ] Targets ≥ 24×24 CSS px (WCAG 2.5.8); house default 44 px for touch buttons.
- [ ] Text contrast ≥ 4.5:1, control borders ≥ 3:1 (WCAG 1.4.3 / 1.4.11), even in greyscale wireframes.
- [ ] Keyboard path works in coded prototypes: visible focus, focus moves to new screen heading, Esc closes overlays.
- [ ] Labelled form fields with inline, specific error messages; nothing users already typed is asked again (WCAG 3.3.7).
- [ ] Marked as a prototype (banner or title) so nobody mistakes it for the live product.
- [ ] Test script has tasks, success criteria and consent wording.

## Common mistakes

- **Jumping to hi-fi.** Stakeholders then comment on colours, not on whether the flow works. Stay greyscale until the structure is approved.
- **Lorem ipsum and placeholder fonts.** Clients can't judge a page they can't read, and real headlines are often 2× longer than the placeholder, which breaks layouts late. Use real copy and the real font from mid-fi onward.
- **Happy path only.** Real users hit validation errors, empty lists and slow networks; untested states become dev guesses.
- **Prototype spaghetti** in Figma: hundreds of noodles between near-duplicate frames. Use interactive components/variants and variables for state; one flow per task.
- **Leading tasks** ("Click Book now to book"). Write scenarios in the user's words without naming UI elements.
- **Testing with colleagues.** They know the product. Recruit people matching the persona; 5 per round finds most of the big problems.
- **Fixing after every session.** You can't tell a pattern from one person. Fix only blockers mid-round.
- **Publishing a prototype URL publicly** before approval, or with real customer data inside. Keep it local or behind access control, and use realistic fake data.

## Verify before done

- Paste the flow map and the list of screens with screenshot file names (mobile + desktop).
- Coded: show the console log of a full click-through (`[proto] screen_view …` lines) or a headless screenshot per screen; `grep -ri lorem` returns nothing; JS passes `node --check` on the extracted script.
- Figma/Penpot: present mode opens at the flow's starting point and reaches the end without dead ends.
- Re-read intake: task, device, fidelity and real-content requirements are all met.

## Handover

- Prototype (HTML folder or Figma/Penpot file link with flow names), screenshots per screen and breakpoint.
- `flow.md` (Mermaid), decisions list, open questions.
- Usability test script + results table and prioritised fixes.
- Notes for developers: states, validation rules, copy deck.

## Examples

1. "Wireframe a sign-up flow for a meal-kit app and make it clickable." → flow map, 6 mid-fi screens with real copy, coded prototype on localhost, screenshots at 390 and 1440 px.
2. "Turn these whiteboard photos into a Figma prototype we can test next week." → Figma page per fidelity, one flow per task with starting points, overlays for modals, a 5-participant test script.
3. "Make a clickable demo of the dashboard for the client meeting on Friday, using our brand font." → mid-fi coded prototype with the real font loaded, realistic sample data, prototype banner, approval request with screenshots.
4. "We use Penpot; prototype the checkout with an address overlay." → Penpot boards with navigate and open-overlay interactions, flow starting point, keyboard-friendly overlay notes for devs.

## References

- `references/fidelity-guide.md`: what each fidelity level contains and when to stop. Read at steps 3–4.
- `references/coded-prototype.md`: structure, patterns, run and screenshot commands. Read at step 5 (coded).
- `examples/clickable-prototype.html`: working single-file starter (tested headless in Chrome).
- `references/figma-penpot-prototyping.md`: flows, interactions, overlays, variables, limits. Read at step 5 (tool).
- `references/usability-test-script.md`: moderated test script and results table. Read at steps 8–9.
- `references/sources.md`: sources for every claim.
