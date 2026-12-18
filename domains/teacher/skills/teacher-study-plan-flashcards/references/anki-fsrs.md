# Anki, FSRS and SM-2 (facts as of 2026-12-18)

## Versions

- Latest stable Anki on the GitHub releases page at check time: 26.11 (26.12 beta in pre-release). The 26.09 notes list "Update FSRS to 6.6.2" (the fsrs-rs library). Check https://github.com/ankitects/anki/releases before quoting a version.
- The FSRS project wiki describes FSRS-7 as its latest algorithm version; which version a given Anki build uses depends on the bundled library. Don't claim a version number without checking the release notes.

## FSRS in Anki (from the Anki manual, Deck Options)

- FSRS is an alternative to Anki's legacy SM-2 scheduler. It is **off by default** and turned on in the FSRS section at the bottom of Deck Options. It is enabled **globally** (all presets), not per preset.
- **Desired retention**: the probability of recall the scheduler aims for when a card comes due. Default **0.90**. The manual advises keeping it **below 0.97**: workload rises sharply as retention approaches 100%. The FSRS project wiki calls 0.70–0.97 reasonable.
- **Optimize**: fits FSRS parameters to your review history. It needs a reasonable amount of history; the health check warns when there are fewer than a few hundred reviews. Monthly optimisation is enough.
- **Learning and relearning steps**: keep them under one day so they can finish the same day (e.g. `10m` or `10m 30m`). Steps like `23h` aren't recommended with FSRS. Use as few as possible.
- **Maximum interval** default: 100 years (36,500 days).

## FSRS model (FSRS project wiki)

- **Retrievability R**: probability of recall right now; falls with time since last review.
- **Stability S**: in FSRS-6 and earlier, the days for R to fall from 100% to 90%. (FSRS-7 splits stability into long- and short-term components.)
- **Difficulty D**: how hard the card is to strengthen; affects how fast stability grows.
- The scheduler sets the next interval so R will equal desired retention on the due date.

## SM-2 (original SuperMemo algorithm, for reference)

- Each item starts with E-Factor 2.5; minimum 1.3.
- Intervals: I(1) = 1 day, I(2) = 6 days, I(n) = I(n−1) × EF (rounded up).
- Grades 0–5; EF' = EF + (0.1 − (5 − q) × (0.08 + (5 − q) × 0.02)).
- Grade < 3: restart repetitions from I(1) without changing EF. Items graded < 4 are repeated in the same session until ≥ 4.
- Anki's legacy scheduler is *based on* SM-2 but differs (4 answer buttons, ease in %, learning steps, modifiers). Don't present raw SM-2 numbers as Anki's behaviour.

## Text import (Anki manual)

- Plain UTF-8 text. Separators: comma, semicolon, tab, space, pipe, colon. Tab is the safest for prose.
- Headers (Anki 2.1.54+), one per line at the top: `#separator:tab`, `#html:true|false`, `#tags:<tags for all>`, `#columns:<names>`, `#notetype:<name>`, `#deck:<name>`, `#notetype column:N`, `#deck column:N`, `#tags column:N`, `#guid column:N`.
- To include a separator or newline in a field, wrap the field in double quotes; double any inner quotes. With HTML on, `<br>` can be used for newlines, and literal `<`, `>`, `&` must be escaped as `&lt;`, `&gt;`, `&amp;`.
- Multi-line cloze needs `<br>` newlines (quoted newlines don't work for multi-line cloze).
- Duplicates are detected by the **first field**; by default a matching note of the same type is updated (options: ignore, or import as new). Updated notes keep their scheduling.
- A GUID column lets you re-import edited notes to update them.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| All text in one field | wrong separator | set `#separator:tab` or pick it in the dialog |
| Text after `<` missing | HTML on with literal `<` | `#html:false` or escape |
| Cards not created for cloze | Basic note type used | `#notetype:Cloze`; first field must contain `{{c1::…}}` |
| Re-import made duplicates | first field changed | keep first field stable or use a GUID column |
| Reviews pile up | too many new cards / retention too high | lower new/day; keep desired retention near default |
