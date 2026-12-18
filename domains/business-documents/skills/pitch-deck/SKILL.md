---
name: pitch-deck
description: Builds an investor or sales pitch deck of at most 15 main slides, with one message per slide, slide-by-slide copy, speaker notes and appendix rules, delivered as an outline plus slide text and rendered to PPTX, PDF or HTML via Marp or python-pptx. Use when the user asks for a "pitch deck", "investor deck", "seed deck", "fundraising presentation", "sales deck", "demo day slides", "startup presentation" or "turn my business plan into slides", or wants an existing deck tightened or reviewed.
license: MIT
metadata:
  author: Fruit Labs
  domain: business-documents
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Pitch deck (investor or sales)

You get a deck of at most 15 main slides. Each slide carries one message, stated as a headline sentence, and is backed by one visual or a few numbers. It comes with speaker notes and an appendix for the detail. Investors skim decks fast. DocSend's research reports under 3 minutes on average, and the business-model section draws the most attention. So the deck must work read alone in that time, and also work spoken in 10 minutes. The structure follows the widely used Sequoia outline (purpose, problem, solution, why now, market, competition, business model, team, financials, vision), adapted for stage and audience.

## Intake

1. **Audience and goal**: investors (which round), customers (sales), or a demo day or competition? Default: seed investors, with the ask being a meeting.
2. **Mode**: sent as a reading deck, presented live, or both? Default: both. Sparse slides, with the detail in the speaker notes and a "send" version that has slightly fuller text.
3. **The ask**: the amount, use of funds and milestones it buys (investor), or the next step (sales)? Default: placeholders `<amount>` and `<milestones>`, flagged.
4. **Proof**: traction, revenue, users, pilots, letters of intent (LOIs), anything measurable with dates? Default: use only what the user gives. With none, lead with problem insight and team.
5. **Inputs**: a business plan, market research, or existing slides? Default: reuse the `market-competitor-research` output for the market and competition slides.
6. **Format**: PPTX (editable), PDF (to send) or HTML? Default: Marp Markdown → PDF and PPTX. Use python-pptx when the user has a branded `.pptx` template.

## Output levels

- **quick**: a 10-slide outline with headline sentences only.
- **standard** (default): up to 15 slides, each with a headline, body copy, a visual brief and speaker notes, rendered to PDF.
- **detailed**: the standard deck plus an appendix (up to 10 slides), a send version vs a present version, and a likely-questions list with short answers.
- **expert**: the detailed deck plus variants for each audience (investor vs customer), a one-page teaser, and a data-room checklist.
- **Audience switch**: `beginner` explains each slide's job. `pro` gives the copy only. `client-ready` delivers the rendered files, with no placeholders and the speaker notes complete.

## Workflow

1. **Storyline first** (review gate 1). Write the 15 headline sentences only. Reading the headlines in order must tell the whole story. Get the user's approval before writing the slides. Use `references/slide-structure.md`.
2. **Slide copy.** For each slide, write a headline (one sentence, at most about 12 words, stating the takeaway), the body (at most about 30 words, or one chart or one table), a visual brief, and speaker notes (60–120 words, about 45–60 seconds).
3. **Numbers.** Every metric gets a date and a definition. "MRR <x> (Nov 2026)" is fine. "Huge growth" isn't. The market numbers come from cited research. Projections are labelled as projections.
4. **Appendix rules.** Move anything that supports but doesn't move the story to the appendix: the detailed financials, cohort data, the product deep-dive, the full competitor matrix, and team bios. The main deck never refers to the appendix for the core argument.
5. **Render** (see `references/rendering.md`):
   - Marp: write `deck.md` with `---` separating slides and speaker notes as HTML comments, then `npx @marp-team/marp-cli@latest deck.md --pdf` (or `--pptx`). PDF and PPTX export need Chrome, Edge or Firefox installed. Use `--allow-local-files` only for trusted local images.
   - python-pptx (latest release 1.0.2): fill the user's branded template layouts, with notes through `slide.notes_slide.notes_text_frame.text`.
   - Never install packages without the user's OK. `npx` downloads Marp, so ask first.
6. **Proof** (review gate 2). Export the PDF and look at every page (convert it to images or open it). Check text overflow, contrast, and numbers matching the notes. Show the pages to the user.
7. **Send version.** It's the same deck with fuller headlines, no animations, and a contact slide. Name the file `<company>_deck_<yyyy-mm>.pdf`.

## Quality bar

- [ ] There are 15 main slides or fewer, and an appendix of 10 or fewer.
- [ ] Each slide has a headline sentence stating one takeaway, and the headlines alone tell the story.
- [ ] Each slide carries one idea, about 30 body words or fewer, and one visual.
- [ ] The text is legible: about 24 pt or larger for body text in presented decks, with high contrast. Check it on the rendered PDF at 50% zoom.
- [ ] Every number is dated, defined and sourced. Projections are labelled.
- [ ] The ask slide states the amount, use of funds (3–4 buckets) and the milestones it reaches.
- [ ] The competition slide is honest: it shows the alternatives, including the status quo, and doesn't use a fake "we tick every box" grid.
- [ ] Speaker notes exist for every main slide and fit 10 minutes in total.
- [ ] Contact details are on the last slide, with placeholders filled in.
- [ ] The rendered PDF was reviewed page by page. Nothing overflows, and the fonts are embedded or safe.

## Common mistakes

| Failure | Why it happens | Fix |
|---|---|---|
| 30 slides | Fear of leaving things out | Main deck of 15 or fewer. Everything else goes to the appendix. |
| Topic headlines ("Market") | Following templates literally | Headlines are claims: "Clinics lose 6 hours a week to scheduling". |
| Walls of text | Reading deck = presenting deck | Make two versions: a sparse one to present and a fuller one to send. |
| A TAM slide with one giant number | Top-down sizing | Show a bottom-up SOM, with the TAM as context. |
| No ask, or a vague ask | Discomfort | Give the amount, use of funds and milestones on one slide. |
| Design first, story last | Tool fun | Approve the headlines before any design. |
| Unverifiable traction | Pressure to impress | Use dated, defined metrics only. Never invent logos or numbers. |
| Fonts swap on export | Custom fonts | Use theme-safe fonts or embed them. Check the PDF, not the editor. |

## Verify before done

1. Count the slides in the source (`grep -c '^---' deck.md` + 1, minus the front-matter fences if used). Confirm there are 15 or fewer main slides.
2. Read the headlines alone, in order. They must tell the story.
3. Render the PDF and look at every page. Report the overflow and contrast issues you fixed.
4. Cross-check each number on the slides against the notes and sources. List any unverified numbers for the user.
5. Check that the notes can be read aloud in about 10 minutes (about 130 words a minute, so 1,300 words or fewer).

## Handover

- `deck.md` (source), `deck.pdf` (send), `deck.pptx` (editable, if asked)
- `speaker-notes.md`, and a likely-questions list (detailed level and up)
- A plain bulleted summary for the user: slide count, open placeholders, unverified numbers, and next steps

## Examples

1. "Make a seed pitch deck for my clinic-scheduling SaaS, raising <amount>, here's my business plan." Gets an approved 15-headline storyline, then the slide copy, notes, and a Marp PDF.
2. "Sales deck for pitching our video production service to hotel chains, 10 slides." Gets a customer-problem-first structure, case-study slots, a pricing-options slide, and a clear next step.
3. "Review my 28-slide deck and cut it down." Gets a headline audit, then a cut to 14 main slides plus an appendix, with a change log.
4. "Turn this outline into a PPTX using our company template." Gets a python-pptx fill of the template layouts with notes, plus the rendered check.

## References

- `references/slide-structure.md`: the 15-slide map for investor and sales decks, what goes on each slide, and the appendix list. Read it at step 1.
- `references/rendering.md`: the Marp and python-pptx commands, the snippet, and the export checks. Read it at step 5.
- `examples/deck.example.md`: a Marp starter with notes, using fake content.
- `references/sources.md`: Sequoia outline, DocSend data, Marp and python-pptx docs.
