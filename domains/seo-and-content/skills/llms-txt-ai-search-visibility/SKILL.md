---
name: llms-txt-ai-search-visibility
description: Plans and checks how a website shows up in AI search and AI assistants. Covers robots.txt rules per AI crawler token (training vs search vs user-initiated fetch), an optional llms.txt file following llmstxt.org, clean crawlable markdown or HTML, structured data, and honest expectations. Use when the user asks for "llms.txt", "show up in ChatGPT/Perplexity/AI Overviews", "AI search optimisation", "GEO", "AEO", "block GPTBot", "let AI crawlers in", "opt out of AI training", or "why doesn't AI cite my site".
license: MIT
metadata:
  author: Fruit Labs
  domain: seo-and-content
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# llms.txt and AI search visibility

Delivers an AI-visibility plan for one site: a robots.txt policy per AI crawler, an optional `llms.txt`, a list of on-site fixes that help retrieval, and a check script run on the real files. The result is honest: `llms.txt` is a community proposal, not a ratified standard, and no vendor guarantees it is read or that any page will be cited. Ordinary SEO foundations (crawlable, indexable, clear, fast pages) matter more.

## Intake
1. **Goal**: appear in AI answers, opt out of model training, or both? Default: **appear in AI search answers, opt out of training**. These are separate crawler tokens.
2. **Site and access**: domain, and can you edit `robots.txt` and add files at the web root? Default: **yes; deliver files for the owner to deploy**.
3. **Content that matters**: the 5–20 pages an assistant should know (products, pricing policy pages, docs, help). Default: **top pages by Search Console clicks plus help/docs**.
4. **Gated or sensitive areas**: logins, checkout, customer data. Default: **disallow admin, cart and account paths; never list them in llms.txt**.
5. **Legal or licensing stance**: does the owner have a policy on training use? Default: **ask; do not decide for them**. Suggest legal review for licensing questions.

## Output levels
- **quick**: robots.txt table (token, purpose, allow/block) and a yes/no on llms.txt.
- **standard** (default): robots.txt policy file, `llms.txt` draft, lint and bot report from `scripts/ai_visibility_check.py`, on-site fix list.
- **detailed**: standard plus per-page extractability review (rendered vs raw HTML, headings, tables), structured data, markdown twins of key pages.
- **expert**: detailed plus server-log sampling plan for AI user-agents, monitoring routine, and a test set of 20 questions to re-ask monthly.
- Audience: **beginner** explains each token in one line; **pro** table only; **client-ready** one-page summary with the "no guarantee" statement up front.

## Workflow
1. **Baseline.** Fetch `https://<domain>/robots.txt` and `/llms.txt` (user's own site, or with permission). Save to `/path/to/audit/`. Check key pages are indexable first (see `web-seo-audit`): AI search features lean on a working search index.
2. **Decide the policy** per token using `references/crawlers-and-policy.md`. Separate three jobs: training crawlers, search/index crawlers, user-initiated fetchers. Blocking a training token does not remove you from that vendor's search answers.
3. **Write robots.txt** groups: one group can list several `User-agent:` lines. Keep the existing `Disallow` rules; add rather than replace. Start from `examples/robots.txt`.
4. **Report**: `python3 scripts/ai_visibility_check.py robots robots.txt --path /blog/` shows per-token allow/block for a path (longest-match, `*` and `$` wildcards).
5. **Draft llms.txt** per `references/llms-txt-format.md`: H1 site name, blockquote summary, optional notes, H2 sections of `- [Title](url): note` links, an `## Optional` section for skippable items. Link only public, canonical, 200-status URLs. Start from `examples/llms.txt`.
6. **Lint**: `python3 scripts/ai_visibility_check.py llms llms.txt`; compare with `examples/llms-bad.txt` to see what fails. Fix until exit 0.
7. **On-site fixes** (these matter most): content present in raw HTML, not only after JavaScript; one clear H1 and logical headings; facts stated in plain sentences and tables; author, date and contact; canonical and sitemap clean; structured data that matches visible text; fast, no interstitial walls.
8. **Optional markdown twins**: serve a `.md` version of key pages and link those from llms.txt. Skip if the CMS cannot keep them in sync; stale twins are worse than none.
9. **Deploy and monitor**: after deploy, re-fetch both files, run the checker on the live copies, and sample access logs for the AI user-agents. Re-test monthly: ask 20 real customer questions in the main assistants and record whether the site is cited.

## Quality bar
- [ ] Each AI token is classified as training, search, or user-fetch, with source and check date in `references/sources.md`.
- [ ] robots.txt is valid (RFC 9309): groups start with `User-agent`, paths begin with `/`, file is UTF-8 at the root.
- [ ] robots.txt is not used as a security control; sensitive areas are protected by authentication.
- [ ] llms.txt passes the lint: H1 first, optional blockquote, H2 sections with markdown link lists.
- [ ] Every llms.txt URL returns 200, is public and canonical.
- [ ] The deliverable states plainly that llms.txt is unratified and no citation is guaranteed.
- [ ] Opt-out and opt-in choices match the owner's answer to intake 1 and 5.
- [ ] No page recommended for AI exposure is blocked by `noindex` or login.
- [ ] No cloaking: AI crawlers and humans receive the same content (Google spam policies).

## Common mistakes
- **Treating llms.txt as access control.** It only suggests content; crawlers do not obey it as a block. Use robots.txt and authentication.
- **Blocking everything "to stop AI".** A blanket `Disallow: /` for `*` also removes you from Search. Target tokens.
- **Assuming one token covers a vendor.** Training, search and user-fetch tokens differ; some fetchers ignore robots.txt. Verify in the vendor docs each time.
- **Promising rankings or citations.** No vendor documents llms.txt as a ranking input; measure instead.
- **Dumping the whole site into llms.txt.** It is a curated map. 10–40 links with notes beat 4,000 URLs.
- **Content only in JavaScript.** Many crawlers do not render. Check raw HTML.
- **Stale file.** Prices, dates and URLs drift. Put a review date in the monthly checklist.
- **Pasting a vendor bot table from a blog.** Tokens change. Use the vendor's page.

## Verify before done
1. Show `ai_visibility_check.py robots` output for `/`, `/blog/` and one private path.
2. Show `ai_visibility_check.py llms` exit 0 on the final llms.txt.
3. Show HTTP status for each llms.txt link (`curl -sI -o /dev/null -w '%{http_code}' <url>` for each, with permission).
4. Re-read intake answers against the policy; confirm training/search choices match.
5. Confirm the live `/robots.txt` and `/llms.txt` serve the new text after deploy.

## Handover
- `robots.txt` additions (diff-style) and `llms.txt`, ready to deploy.
- Checker output saved as `ai-visibility-report.md`.
- On-site fix list with owner and effort.
- Monthly re-test sheet (20 questions, citation yes/no) and next review date.

## Examples
1. "Add an llms.txt to our site and tell me if it helps." → Draft file, lint result, honest note on evidence, on-site fixes.
2. "Block AI training but stay visible in ChatGPT and Perplexity search." → Per-token robots.txt policy with sources, checker report, caveats on fetchers that ignore robots.txt.
3. "Why does no AI assistant mention my shop?" → Indexability and extractability review, structured data, 20-question test baseline.
4. "Is GEO just SEO?" → Short explainer plus what is different (extractable facts, citations, monitoring).

## References
- `references/crawlers-and-policy.md`: token types, policy recipes; read at step 2.
- `references/llms-txt-format.md`: format rules and limits; read at step 5.
- `references/sources.md`: URLs and check dates; read before quoting a token or claim.
- `scripts/ai_visibility_check.py`: local robots and llms.txt checker (no network).
- `examples/`: good and bad llms.txt, sample robots.txt.
