# User flows

## Which diagram
| Diagram | Shows | Use when |
|---|---|---|
| Task flow | One linear path for one task, no branches | Explaining the ideal path; early scoping |
| User flow | One task with entry points, decisions, errors, exits | Before wireframes; hand-off to devs |
| Wireflow | User flow with screen thumbnails as nodes | Mid-fi stage, mobile apps |
| Journey map | End-to-end experience across channels and time, with emotions | Strategy, cross-team alignment |
| Site map | Information architecture (pages and hierarchy) | Navigation and content structure |

## Mermaid conventions
- `flowchart TD` (top-down) for mobile/linear flows, `LR` for wide flows.
- Shapes: `([Start/End])` stadium = entry/exit, `[Screen]` rectangle = screen, `{Decision?}` diamond = user or system decision, `[/Input/]` parallelogram = data entry, `[[System action]]` = background process.
- Label edges with the user action or condition: `-->|Taps Continue|`.
- Error paths in a separate class so they stand out.

## Template: password reset
```mermaid
flowchart TD
  start([Login screen]) -->|Taps 'Forgot password'| req[/Enter email/]
  req --> valid{Email format valid?}
  valid -->|No| errfmt[Inline error: check the email] --> req
  valid -->|Yes| send[[Send reset link if account exists]]
  send --> sent[Screen: 'Check your inbox' - same message whether or not the account exists]
  sent -->|Opens link| linkok{Link valid and under 30 min old?}
  linkok -->|No| expired[Screen: link expired, send a new one] --> req
  linkok -->|Yes| newpw[/Enter new password, paste allowed/]
  newpw --> rules{Meets rules?}
  rules -->|No| errpw[Show which rule failed] --> newpw
  rules -->|Yes| done([Signed in, confirmation shown])
  sent -->|No email after 2 min| resend[Resend link, rate limited] --> sent
  classDef error fill:#fee2e2,stroke:#b91c1c,color:#7f1d1d;
  class errfmt,expired,errpw error;
```
Design notes captured by the flow: same message for unknown accounts (no account enumeration), paste allowed in password fields (WCAG 3.3.8), rate-limited resend, expiry stated.

## Checklist per flow
- [ ] Every entry point listed (deep link, notification, nav, search)
- [ ] One success end state; other exits explicit (cancel, abandon, contact support)
- [ ] Every decision has all branches labelled
- [ ] Errors: validation, empty, timeout/offline, permission denied, out of stock/limits
- [ ] Step count noted; any step that can be removed or merged flagged
- [ ] Data asked twice? → autofill or reuse (WCAG 3.3.7 Redundant Entry)
- [ ] Renders without syntax errors

## FigJam (or any whiteboard)
- Use the tool's flowchart shapes and connectors; same shape meanings as above, with a legend in the corner.
- One section per task; name sections after the user goal.
- Put real screen thumbnails under nodes once mid-fi exists (wireflow).
- Keep the Mermaid source in the repo as the version-controlled truth; the board is for workshops.
