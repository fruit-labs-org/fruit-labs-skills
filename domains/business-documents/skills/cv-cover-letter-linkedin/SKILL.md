---
name: cv-cover-letter-linkedin
description: Writes or rewrites a CV or resume, a cover letter and a LinkedIn profile (headline, About, experience) tailored to a job description, in ATS-safe formatting with quantified achievements drawn only from the user's real history, never invented. Use when the user says "write my resume", "update my CV", "tailor my CV to this job", "cover letter for this role", "fix my LinkedIn", "LinkedIn headline", "LinkedIn About section", "ATS friendly resume" or "why am I not getting interviews".
license: MIT
metadata:
  author: Fruit Labs
  domain: business-documents
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# CV, cover letter and LinkedIn profile

You get a job-search pack tailored to one target role. It has an ATS-safe CV (single column, standard headings, a text-based file), a one-page cover letter, and LinkedIn headline, About and experience text that fit the platform's character limits. Every bullet is an achievement built from the user's real facts, in the form action + what + measurable result. **Nothing is invented.** Where a number is missing, the agent asks for it or uses a qualitative result. It never fabricates metrics, titles, dates, employers or credentials.

## Intake

1. **Target role**: paste the job description (JD), or give the title, level and industry. Default: tailor to the pasted JD. Without one, use a general version for the stated title.
2. **Source material**: the current CV, LinkedIn text, or a plain list of jobs (title, employer, dates, what you did). Default: ask. This one can't be skipped.
3. **Numbers**: for each role, scale (team size, budget, users, clients) and results (%, time saved, revenue, rankings)? Default: ask 1–2 questions per role. If no numbers exist, use honest qualitative outcomes.
4. **Region and convention**: US-style resume (no photo, 1–2 pages) or another country's CV norms (photo, date of birth and similar are expected in some places)? Default: US/international style, with no photo, age or marital status.
5. **Length and level**: early career (1 page) or experienced (2 pages)? Default: 1 page under about 10 years' experience, otherwise 2.
6. **Pieces wanted**: CV, cover letter, LinkedIn, or all three? Default: all three for a job application. LinkedIn only for "fix my profile".

## Output levels

- **quick**: a tailored summary, plus 3 rewritten bullets for each recent role, plus a keyword gap list.
- **standard** (default): the full CV, a cover letter, and a LinkedIn headline, About and top 2 experience entries.
- **detailed**: the standard pack plus a master CV (everything) and a tailored CV, a keyword-match table against the JD, and 3 headline variants.
- **expert**: the detailed pack plus achievement stories (situation, task, action, result) for interviews, a recruiter outreach message, and a variant for a second target role.
- **Audience switch**: `beginner` explains the ATS and bullet formula. `pro` gives the content only. `client-ready` delivers the final DOCX or PDF and paste-ready LinkedIn text.

## Workflow

1. **Parse the JD.** Pull out the exact title, the must-have hard skills, tools, certifications, responsibilities and outcomes. Rank them by how often and how prominently they appear.
2. **Map the evidence.** For each JD requirement, find the user's real evidence. Mark gaps honestly. Gaps are addressed in the cover letter or left out, never faked.
3. **Write the CV** with `references/cv.md`:
   - The structure is a header (name, city, phone, email, LinkedIn URL as placeholders), then the target title as a headline, a summary (3 lines), skills, experience, education, and certifications.
   - Bullets follow the formula **verb + what + how + result (number)**, for example "Cut invoice processing time 40% by automating approvals in <tool>". Use 3–6 bullets per recent role and fewer for older ones.
   - Use the JD's exact terms where they're true (a title, a tool name spelled the same way).
4. **ATS-safe format.** One column, no tables, text boxes, graphics or icons for contact details. Use standard headings ("Work Experience", "Education", "Skills"). Save as `.docx` or a text-based PDF. Put contact details in the body, not the header or footer.
5. **Cover letter** (`references/cover-letter.md`): about 250–350 words in 3–4 paragraphs. A hook tied to the company, 2 proof stories that match the top JD needs, the gap addressed if relevant, and one ask.
6. **LinkedIn** (`references/linkedin.md`): a headline of 220 characters or fewer (the first ~60–70 show in search and comments). An About section of 2,600 characters or fewer, where the first ~3 lines must hook before "see more". Experience entries reuse the CV bullets in first person.
7. **Review gate.** Show the user the evidence map and the bullets with numbers marked `[confirm]` before formatting.
8. **Export and proof.** Export the DOCX or PDF. Then run a text-extraction check (below) to prove the ATS can read it.

## Quality bar

- [ ] There are no invented facts. Every title, date, employer, metric and credential traces to the user's input.
- [ ] The CV uses one column, standard headings, no tables, text boxes or images, and keeps contact details in the body. It's a DOCX or text-based PDF.
- [ ] The exact target job title appears in the headline or summary (where truthful).
- [ ] At least 70% of the experience bullets show a result. Numbers are used wherever the user has them.
- [ ] The top JD hard skills appear in the context of experience, not just in a keyword list. No keyword stuffing.
- [ ] The CV is 1 page under about 10 years' experience and 2 pages at most otherwise.
- [ ] Dates are consistent (Mon YYYY – Mon YYYY), with no unexplained overlaps.
- [ ] The cover letter is at most 1 page, specific to this company and role, and ends with one ask.
- [ ] The LinkedIn headline is 220 characters or fewer and the About section 2,600 or fewer, counted.
- [ ] No age, photo, marital status or ID numbers unless the target country's convention requires them and the user agrees.
- [ ] Spelling and grammar have been checked. Tense is consistent (past for old roles, present for the current one).

## Common mistakes

| Failure | Why it happens | Fix |
|---|---|---|
| Duty lists ("Responsible for...") | Copying the old JD | Rewrite as verb + result. Ask "so what happened?" |
| Invented or inflated numbers | Pressure to quantify | Ask the user. Use honest scale ("for 30 clients") or qualitative results. |
| A two-column designer template | It looks modern | Use one column. ATS parsers can scramble columns, tables and text boxes. |
| One CV for every job | Time | Keep a master CV, and tailor the summary, skills and top bullets per JD. |
| Keyword stuffing, white text | Gaming the ATS | Show each keyword in context. Recruiters read it after the filter. |
| A generic cover letter | Reusing a template | Name the company's specific need and match 2 proof stories to it. |
| LinkedIn headline = job title only | Default setting | Role + speciality + proof or value, within 220 characters. |
| Scanned or image PDF | Exporting from a design tool | Export text-based. Verify it with text extraction. |

## Verify before done

1. Extract the text from the exported file and read it in order. If `pdftotext` is installed, run `pdftotext -layout cv.pdf - | head -60`. For DOCX, `python3 -c "import zipfile,re;x=zipfile.ZipFile('cv.docx').read('word/document.xml').decode();print(re.sub('<[^>]+>',' ',x)[:3000])"`. Sections must appear in order with no garbled columns.
2. Count the characters for the LinkedIn fields: `python3 -c "print(len(open('headline.txt').read().strip()))"` (and the same for `about.txt`).
3. Keyword check: list the top 10 JD terms, and mark each one present or absent, with where it appears.
4. Trace every number in the CV back to the user's message. List any marked `[confirm]`.

## Handover

- `cv_<target-role>.docx` and `.pdf`, plus `cv_master.md`
- `cover-letter_<company>.docx` / `.md`
- `linkedin.md` (headline, About, experience entries, character counts)
- A plain bulleted note: the keyword gaps, the `[confirm]` items, and the next steps (for example, ask two colleagues for recommendations)

## Examples

1. "Here's my CV and a JD for Senior Product Manager. Tailor it." Gets an evidence map, a rewritten summary and bullets using the JD terms, an ATS-safe DOCX, and a keyword table.
2. "Write a cover letter for this marketing coordinator role, I'm switching from teaching." Gets a career-change letter that maps transferable proof (for example, ran parent communications for 300 families) to the JD needs.
3. "Fix my LinkedIn headline and About, I'm a freelance motion designer." Gets 3 headline options within 220 characters and an About section of 2,600 characters or fewer, with a hook, proof, services and a call to action, with the counts shown.
4. "Why am I not getting interviews? CV attached." Gets an ATS parse check, a bullet audit (duties vs results), the tailoring gaps, and a prioritised fix list.

## References

- `references/cv.md`: section order, the bullet formula with a verb bank, ATS rules, and regional notes. Read it at step 3.
- `references/cover-letter.md`: the structure, openings that work, and career-change and gap handling. Read it at step 5.
- `references/linkedin.md`: headline formulas, the About structure, experience, the limits. Read it at step 6.
- `references/sources.md`: ATS and LinkedIn sources.
