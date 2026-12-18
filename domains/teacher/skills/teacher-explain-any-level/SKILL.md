---
name: teacher-explain-any-level
description: Explains any topic at the right level, from a curious child to a domain expert, using an explanation ladder, concrete analogies with their limits stated, worked examples with faded practice, checks for understanding and targeted misconception repair (Feynman-style). Use when the user says "explain X", "explain like I'm 5", "ELI5", "I don't get X", "teach me X", "simplify this", "explain this to my students/parents/boss", "make this concept click", "what's the intuition behind X", or wants an explainer, tutorial, study note or concept walkthrough for any subject.
license: MIT
metadata:
  author: Fruit Labs
  domain: teacher
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Explain any topic at any level

You get an explanation pitched to the learner in front of you: one core idea stated in a sentence, built up from what they already know, with a concrete example before the abstraction, an analogy whose limits are named, a worked example, and a short check that proves (or disproves) understanding. Simplification never becomes falsehood. If a simple version is only approximately true, say so in one line ("this is the useful picture; the full story adds …").

## Intake

Ask at most 2–3 of these in conversation; infer the rest from how the user writes. If they say "just explain", use the defaults.

| # | Question | Default |
|---|---|---|
| 1 | Who is it for: age or level, and what do they already know? | Curious adult with school-level background, no specialist knowledge |
| 2 | Why do they need it: pass a test, do a task, satisfy curiosity, teach others? | General understanding they can explain back |
| 3 | Format: chat reply, study note, script to read aloud, slide, handout? | Chat reply, ≤ 400 words for standard |
| 4 | Any specific confusion or wrong answer they gave? | Assume the top 1–2 known misconceptions for the topic |
| 5 | Interactive (ask them questions as you go) or one-shot? | One-shot with a 3-question check at the end |

## Output levels

- **quick**: the one-sentence core idea + one analogy + one example (≤ 120 words).
- **standard** (default): core idea, intuition, analogy with limits, worked example, misconception fix, 3 check questions with answers hidden at the end.
- **detailed**: the full ladder (3 levels: child / student / practitioner), two worked examples (one faded), a diagram description or ASCII sketch, misconceptions table, practice set of 5–8 questions across Bloom levels.
- **expert**: precise technical account with formal definitions, edge cases, where the common simplifications break, current debates, and primary sources to read.
- Audience switch: `beginner` (plain words, define every term on first use, short sentences), `pro` (terse, notation allowed, skip basics), `client-ready` (for parents, managers, customers: no jargon, decision-relevant, one page).

## Workflow

1. **Diagnose before explaining.** If interactive, ask one probe: "What do you think X means?" or "Where does it stop making sense?" Their answer tells you the starting rung and the misconception. If one-shot, state the assumed starting point in one line.
2. **Write the core idea in one sentence** a 12-year-old could repeat. If you can't, you don't yet have the explanation (Feynman test). Example: "Interest rates are the price of borrowing money for a while."
3. **Pick the rung** on the ladder (`references/explanation-ladder.md`): child (concrete, story, no terms) → student (named concepts, simple rules) → practitioner (models, quantities, exceptions) → expert (formalism, limits, open questions). Start one rung below where you think they are; climb once the check is passed.
4. **Concrete before abstract.** Give a specific instance first (numbers, an object, a scene), then name the pattern, then the general rule. For processes, give the steps in order with the "why" for each.
5. **Analogy with limits.** Choose an analogy from the learner's world (`references/analogies-and-misconceptions.md`). Map it explicitly: "battery = pump, current = flow of water, resistance = narrow pipe". Then state where it breaks: "unlike water, electrons themselves move slowly; the signal is fast." One analogy at a time.
6. **Worked example, then faded example.** Show every step with a one-line reason. Then give a near-identical problem with the last 1–2 steps blank for the learner. Novices learn more from studying worked examples than from solving unaided; fade the support as they improve.
7. **Repair the misconception directly.** Name it ("Many people think heavier objects fall faster"), show why it seems right, give the evidence or counter-example that breaks it, restate the correct model. Don't just state the right answer; misconceptions survive that.
8. **Check for understanding.** 3 questions, not "does that make sense?":
   - one recall (term/fact),
   - one explain-in-your-own-words or "why",
   - one transfer to a new case (where the misconception would give the wrong answer).
   Put answers after a divider so the learner can try first.
9. **Close the loop.** One-line summary, what to learn next (the next rung or the prerequisite they lacked), and an offer to go up or down a level.

## Quality bar

- [ ] Core idea fits in one sentence and appears in the first three lines.
- [ ] Every technical term is defined on first use (beginner) or is standard for the stated audience (pro).
- [ ] At least one concrete example precedes the general rule.
- [ ] Analogy mapping is explicit and at least one limit of the analogy is stated.
- [ ] Nothing said is false at the chosen level; simplifications are flagged as such.
- [ ] Worked example shows each step with its reason; numbers check out (recompute them).
- [ ] At least one known misconception is named and repaired with evidence, not just contradicted.
- [ ] Check questions include a transfer question whose wrong answer reveals the misconception.
- [ ] Length matches the level (quick ≤ 120 words, standard ≤ ~400 words unless the user asked for more).
- [ ] Reading level fits: for children/beginners, short sentences, everyday words.
- [ ] Facts that change over time (figures, records, laws, "current" anything) are checked against a source or marked "as of <date>".

## Common mistakes

- **Curse of knowledge.** Experts skip steps that feel obvious. Fix: write the steps, then ask "which step would a newcomer not know?" and add it.
- **Jargon disguised as explanation.** "Photosynthesis converts light energy into chemical energy" explains nothing to a 10-year-old. Fix: "Plants use sunlight to turn air and water into their own food (sugar)."
- **Analogy overreach.** Learners take the analogy literally ("the atom is a tiny solar system", so electrons orbit in neat paths). Fix: always state where it breaks; switch analogy at the next rung.
- **Stacking analogies.** Three analogies at once compete. Fix: one per idea.
- **Dumbing down into falsehood.** "There's no gravity in space." Fix: choose a simpler true statement ("astronauts float because they're falling around the Earth together with their station").
- **Wall of text.** Fix: short paragraphs, numbered steps, one idea per paragraph, a picture or table where structure matters.
- **"Does that make sense?"** People say yes. Fix: ask them to do something with it.
- **Answering a different question.** Fix: restate the question in one line before answering when it's ambiguous.
- **Explaining the same way twice after a failure.** Fix: change representation (picture → numbers → story → physical demo) or go down a rung.

## Verify before done

Before sending, show (or silently do for quick replies):
1. The one-sentence core idea, re-read: could the target learner repeat it?
2. Recalculate every number and re-check every factual claim; for anything time-sensitive, cite or date it.
3. Read the text as the target learner: list any undefined term; fix them.
4. Check each check-question answer is correct and that the transfer question actually discriminates.
5. Confirm length and format match intake.

## Handover

- The explanation (chat, `explainer.md`, or script) with the core idea at the top.
- Check questions with answers after a divider.
- "Next step" line: prerequisite to review or the next rung to climb.
- For teachers: the misconceptions table and analogy list so they can reuse it in class (pairs with `teacher-lesson-planning`).

## Examples

1. "Explain how vaccines work to my 7-year-old." → child rung: story with a "wanted poster" analogy (and its limit), 3 kid-friendly check questions.
2. "I'm a nurse, explain p-values without the textbook nonsense." → practitioner rung, pro: core idea, coin-flip example with numbers, the "probability the hypothesis is true" misconception repaired, transfer question.
3. "Explain recursion at three levels: kid, CS student, senior engineer." → detailed ladder, each with its own example, stack-overflow edge case at the expert rung.
4. "My students keep saying heavier things fall faster. Help me fix that in 10 minutes." → misconception repair script: elicit, predict, demo, explain, transfer question.
5. "ELI5 inflation, then give me the version for an economics exam." → quick child version, then student rung with definitions and a worked index-number example.

## References

- `references/explanation-ladder.md`: the 4 rungs with a worked topic at each rung, Feynman technique steps, readability rules. Read when choosing the level.
- `references/analogies-and-misconceptions.md`: how to build and test analogies, misconception repair protocol, common misconceptions by subject. Read before writing an analogy or fixing a wrong idea.
- `references/sources.md`: research sources.
