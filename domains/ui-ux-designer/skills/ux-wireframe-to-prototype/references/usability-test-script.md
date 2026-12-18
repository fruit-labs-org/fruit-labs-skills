# Usability test script (moderated, 30 min, think-aloud)

Plan: 5 participants who match the target user, one round; fix; test again. Record only with written consent; store recordings privately and delete on the agreed date.

## Setup checklist
- [ ] Prototype link opens at the right flow start, on the participant's device size
- [ ] Recording tool tested; notes template open; observer muted, camera off
- [ ] Consent form sent and signed; incentive ready (if any)
- [ ] Pilot run with one person done; script timing checked

## Script
**Intro (3 min)**
"Thanks for helping. We're testing the design, not you; there are no wrong answers. This is a prototype, so some things won't work; that's fine. Please think aloud: say what you're looking at, what you expect and what confuses you. I may not answer questions during tasks, because I want to see what you'd do on your own. Is it OK if we record the screen and audio? You can stop at any time."

**Warm-up (3 min)**
- "Tell me about the last time you <did the real-world activity>."
- "What did you use? What was annoying?"

**Tasks (15–18 min)**. Scenario in the user's words, never the UI's words.
| # | Scenario | Success = | Max time |
|---|---|---|---|
| 1 | "Your phone screen cracked this morning. Get it booked in for repair today." | Reaches confirmation with a same-day slot | 4 min |
| 2 | "You realise you typed the wrong model. Fix it." | Edits model without restarting | 3 min |
| 3 | <task> | <observable end state> | <n> min |

After each task: "How easy or hard was that, 1 (very hard) to 7 (very easy)? Why?" (Single Ease Question)

Neutral prompts only: "What are you thinking?" "What would you expect to happen?" "What would you do if I weren't here?" Never: "Did you see the button?"

**Wrap-up (5 min)**
- "What was the most confusing part?"
- "If you could change one thing, what would it be?"
- "Anything you expected to see but didn't?"

## Results table
| Task | P1 | P2 | P3 | P4 | P5 | Success | Median time | SEQ median |
|---|---|---|---|---|---|---|---|---|
| 1 | ✓ | ✓ (help) | ✗ | ✓ | ✓ | 3/5 clean, 4/5 any | 2:10 | 5 |

## Findings
| # | Problem (observed behaviour) | Hit by | Severity 0–4 | Evidence (quote/timestamp) | Fix |
|---|---|---|---|---|---|
| 1 | Didn't see the time slots below the fold on mobile | 3/5 | 3 | P3 04:12 "where do I pick a time?" | Move slots above the fold; show count |

Severity: 0 not a problem, 1 cosmetic, 2 minor, 3 major, 4 catastrophe (fix before release). Weigh frequency, impact and persistence.

## Rules
- Fix only blockers between sessions; otherwise keep the prototype stable for the round.
- Report what people **did**, then what they **said**. Behaviour wins when they conflict.
- 5 users find most issues for one user group; test each distinct user group separately.
