# Figma and Penpot prototyping

Feature names change often; confirm in the tool's help centre (links in `sources.md`) before promising a specific interaction.

## Figma
- **Flows and starting points:** each flow begins at a frame marked as a starting point; name it after the task ("Book a repair"). Presentation opens a chosen flow.
- **Interactions:** trigger (on click/tap, on drag, while hovering, while pressing, keyboard/gamepad, mouse enter/leave, mouse down/up, after delay, video triggers) → action (navigate to, back, change to, open/swap/close overlay, scroll to, open link, set variable, set variable mode, conditional, video controls).
- **Overlays** for modals, sheets, menus; set position and "close when clicking outside".
- **Interactive components:** define interactions between variants of a component set (e.g. checkbox off → on) once; every instance works in the prototype. Cuts frame count dramatically.
- **Variables, conditionals, expressions:** variable types are boolean, number, string and colour. Use them for cart count, logged-in state, form step, theme mode. Conditional actions give if/else branches. Variable modes can switch light/dark or language inside a prototype.
- **Smart Animate** matches layers by name between frames to animate changes. Keep layer names identical across frames or the animation jumps.
- Share with "can view" and prototype-only links for testers; turn off comments for test sessions.

## Penpot
- Open-source, browser-based, self-hostable. Prototype mode connects **boards**.
- **Flows:** multiple flows, each with a starting board; View mode has a flow switcher.
- **Triggers:** on click, mouse enter, mouse leave, after delay (timer).
- **Actions:** navigate to, open overlay, toggle overlay, close overlay, previous screen (back), open URL.
- **Overlays:** design the overlay as its own board, then open it with a position and background options.
- **Design tokens:** native tokens in DTCG format, organised in sets combined into themes; import/export JSON. Good fit when developers use the same token file.
- Limits to check before choosing: as of mid-2026 Penpot's own roadmap post lists smart animate, scrollable boards and component interactions as upcoming. If the prototype depends on rich animation, verify they've shipped or use a coded prototype.

## Choosing
| Need | Pick |
|---|---|
| Stakeholders comment in the file, team already on it | Figma |
| Open source, self-hosted, data must stay on own servers, DTCG tokens shared with code | Penpot |
| Real typing, validation, responsive behaviour, AI builds it end to end | Coded prototype |
| Micro-interaction / motion is the thing being tested | Figma Smart Animate or coded |

## Hygiene (any tool)
- One page per fidelity level; archive old explorations on a separate page.
- Frame names `01 Home`, `02 Details`, `02b Details – error`: order and state readable at a glance.
- Use components from the design system; detach only on throwaway explorations.
- Before a test, click through every flow in presentation mode on the target device size.
