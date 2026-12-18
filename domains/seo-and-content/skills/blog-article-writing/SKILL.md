---
name: blog-article-writing
description: Researches and writes a sourced blog article of about 1,000 words from brief to publish-ready draft: search intent, outline, first-hand experience, citations to primary sources, fact-check log, title and meta description, and author/date signals, following Google's helpful people-first content guidance, E-E-A-T and spam policies (scaled content abuse, site reputation abuse), with an honest AI-assistance disclosure where it fits. Use when the user asks to "write a blog post", "write an article about", "SEO blog article", "content brief", "1000-word article", "ghostwrite a post", "refresh an old blog post", or "turn these notes into an article".
license: MIT
metadata:
  author: Fruit Labs
  domain: seo-and-content
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Blog article writing

Delivers a publish-ready article (default ~1,000 words) plus its brief, source list and fact-check log. The article answers one reader question better than the current results, shows who wrote it and why they're credible, cites primary sources for every non-obvious fact, and meets Google's people-first content self-assessment and spam policies. It is written to be useful if search engines didn't exist.

## Intake
1. **Topic and reader question**: what will the reader be able to do or decide after reading? Default: **turn the topic into one "how/what/why/which" question and confirm it**.
2. **Audience and expertise level**: Default: **informed beginner; define terms once**.
3. **Author and first-hand input**: who is the byline, and what experience, data, photos or examples can they add? Default: **ask for 2–3 real examples or opinions from the author; without them, label the piece as a researched explainer, never invent experience**.
4. **Length and format**: Default: **1,000 words ±15%, H2 sections, one table or list where it helps**.
5. **Search focus**: target query and region if any. Default: **one primary query inferred from the topic; check the live results' intent before outlining**.
6. **AI disclosure policy**: does the publisher disclose AI assistance? Default: **follow the site's policy; if none, recommend a short "How we made this" note when AI did substantial drafting**.
7. **Sensitive topic (health, money, legal, safety)?** Default: **no; if yes, require a qualified reviewer named on the page**.

## Output levels
- **quick**: brief + outline with sources to use (no full draft).
- **standard** (default): brief, full draft, title tag and meta description, source list, fact-check log, `article_check.py` output.
- **detailed**: standard plus internal link suggestions, image/alt plan, structured data (Article + author), social snippet, and a refresh date.
- **expert**: detailed plus SERP gap analysis of the top results, original data or example built for the piece, expert quote requests, and a distribution plan.
- Audience: **beginner** gets the draft plus notes on why each section exists; **pro** gets draft and brief only; **client-ready** gets a clean doc with tracked open questions for the author.

## Workflow
1. **Brief** (`references/article-brief-template.md`): reader question, intent, angle, what the author knows first-hand, must-cover sub-questions, sources to use, word target, CTA, internal links.
2. **Check intent.** Look at what currently ranks for the query (format, depth, freshness). Match the intent (guide vs list vs comparison vs definition); win on usefulness and evidence, not length.
3. **Research primary sources** (`references/research-and-fact-check.md`): official docs, standards, laws, original studies, first-party data. Secondary articles only to find primary sources. Record each source with URL, publisher, date and the exact claim it supports.
4. **Outline**: H1 = the promise; intro answers the question in 2–3 sentences; H2s = the sub-questions in the order a reader asks them; one section of first-hand experience or worked example; short summary with the next step.
5. **Draft fast, then cut.** Lead each section with its answer. Use the author's examples. Put numbers with their source and date. No filler, no "in today's fast-paced world".
6. **Cite.** Inline links on the claim, to the primary source, with descriptive anchor text. Quote sparingly and exactly.
7. **Fact-check** every number, name, date, quote and instruction against its source; log it. Re-run any step-by-step instructions yourself if possible. Anything unverifiable is cut or clearly labelled as opinion.
8. **Who / How / Why signals**: byline linking to an author page with relevant background; published and updated dates (update only for real changes); a "How we made this" note if AI or automation did substantial work; reviewer for YMYL topics.
9. **SEO finishing**: title tag (primary topic first, distinct promise), meta description, descriptive H2s, 2–5 internal links to relevant pages, alt text for informative images, Article structured data with author.
10. **Run the checker**: `python3 scripts/article_check.py draft.md --target 1000` and fix every `[FIX ]` line (placeholders, uncited "studies show", filler, missing byline/date, heading order, length).
11. **Final read aloud** against the brief.

## Quality bar
- [ ] Answers the reader question in the first 3 sentences.
- [ ] Contains original value: first-hand experience, data, example or analysis not found in the top results (Google helpful content self-assessment).
- [ ] Every non-obvious fact links to a primary source; fact-check log covers every number, date, name and quote.
- [ ] Clear byline, author page, published/updated dates; YMYL content names a qualified reviewer (Who/How/Why; E-E-A-T, trust first).
- [ ] AI assistance, where substantial, is reviewed by a human, fact-checked and disclosed per site policy (Google guidance on generative AI content).
- [ ] Not part of a pattern of mass-produced low-value pages (scaled content abuse) and not third-party content placed to exploit a host site's ranking (site reputation policy).
- [ ] Word count within ±15% of target; one H1; logical H2/H3; average sentence ≤ 22 words (`article_check.py` passes).
- [ ] Unique title tag and meta description; descriptive internal link anchors; alt text on informative images (WCAG 2.2 SC 1.1.1, 2.4.4).
- [ ] No plagiarism: quotes marked and attributed; paraphrases change structure, not just words.

## Common mistakes
- **Writing from other blogs.** Copies their errors and adds nothing. Fix: primary sources plus the author's experience.
- **Inventing experience.** "When we tested 20 tools…" with no test. Deceptive and against Google's Who/How guidance. Fix: only claim what happened; otherwise frame as research.
- **Padding to a word count.** Long intros and repeated summaries hurt readers. Fix: the length follows the question; 1,000 is a target, not a quota.
- **Faking freshness.** Changing the date without changing content is a search-engine-first warning sign. Fix: update dates only with substantive edits and say what changed.
- **"Studies show" without a link.** Fix: cite the study or cut the claim.
- **Publishing AI drafts unchecked.** Models produce confident errors, including in titles, meta descriptions and alt text. Fix: human fact-check of every claim; log it.
- **Scaling one template across hundreds of keywords.** That's the scaled content abuse pattern, however the pages are produced. Fix: publish fewer, genuinely useful articles.
- **Hosting sponsored or third-party "partner" articles to ride the site's authority** on topics unrelated to the site. Site reputation policy risk. Fix: editorial oversight, topical fit, clear labelling, or decline.
- **Keyword in every heading.** Reads like spam, helps nothing. Fix: headings that describe their sections.

## Verify before done
1. Show `article_check.py` output with exit 0 (or each remaining `[FIX ]` justified).
2. Show the fact-check log: every claim → source URL → checked yes/no.
3. Click-test every link (exists, says what you cite, no paywall surprise).
4. Re-read against the brief: reader question answered, author input used, CTA and internal links present.
5. Run the Google helpful-content self-assessment questions (`references/research-and-fact-check.md`) and note any "no".

## Handover
- `brief.md`, `draft.md` (with title tag, meta description, slug, excerpt), `sources.md`, `fact-check-log.csv`.
- Image list with alt text; Article JSON-LD snippet (detailed and above).
- Open questions for the author (marked `[AUTHOR: ...]`), and a suggested review/refresh date.

## Examples
1. "Write a 1,000-word blog post on how small shops can reduce card payment disputes. I run a shop and have examples." → Brief, interview questions for the author's examples, sourced draft citing card-network/official guidance, fact-check log.
2. "Refresh our 2023 article on email deliverability, it's outdated." → Change list vs current Gmail/Yahoo/Outlook sender rules, updated draft, honest "Updated on" note describing changes.
3. "Make me a content brief for 'how to choose a running shoe' for our physio clinic blog." → Quick-level brief with intent analysis, outline, primary sources, reviewer requirement for health claims.
4. "Turn these meeting notes into an article for our engineering blog." → Draft built from the notes as first-hand experience, terms defined, claims checked, byline and date.

## References
- `references/article-brief-template.md`: brief, outline and title/meta template; read at steps 1–4.
- `references/research-and-fact-check.md`: source hierarchy, fact-check log format, helpful-content self-check, AI disclosure options, spam-policy guardrails; read at steps 3, 7, 8.
- `references/sources.md`: Google guidance URLs.
- `scripts/article_check.py`: pre-publish checker for Markdown drafts; samples in `examples/`.
