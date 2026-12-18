# Research, fact-check, disclosure and policy guardrails

## Source hierarchy (use the highest available)
1. Primary: official documentation, laws/regulations, standards bodies, original research papers, government statistics, company filings, first-party data, the author's own tests.
2. Reputable secondary reporting that cites primary sources (use it to find the primary).
3. Expert commentary (attributed, with credentials).
Avoid as sole support: content farms, undated posts, AI chat answers, forum claims without evidence.

Record for every source: publisher, title, URL, publication/updated date, date accessed, exact claim supported.

## Fact-check log (`fact-check-log.csv`)
```
id,claim_as_written,type(number|date|name|quote|instruction|definition),source_url,source_says,status(verified|corrected|cut|opinion),checked_by,checked_on
```
Rules:
- Numbers: same unit, same population, same year as the source. Round only as the source allows.
- Quotes: exact words, linked to where they were said.
- Instructions: run them yourself where possible; note product version/date.
- Time-sensitive facts: add "as of <month year>".

## Google's people-first self-check (abridged from Search Central)
Answer yes/no; any "no" needs a fix or a reason.
- Does it provide original information, reporting, research or analysis?
- Does it go beyond obvious, rewritten material from other sources?
- Would a reader leave feeling they learned enough to achieve their goal?
- Does it clearly show first-hand expertise and depth where relevant?
- Is it free of easily verified factual errors?
- Is it clear who wrote it, and is there background on the author?
- Warning signs: made mainly to attract search visits; lots of automation across many topics; summarising others without adding value; chasing a word count; changing dates to seem fresh.

E-E-A-T: experience, expertise, authoritativeness, trust; trust matters most. It is not a single ranking factor; it describes what good content shows, and matters more for YMYL topics (health, money, safety, society).

## AI assistance: what Google says and disclosure options
- Using generative AI is not against Google's guidelines by itself; generating many pages without adding value can violate the scaled content abuse policy.
- Google: it is critical to fact-check and review AI-generated content, including titles, meta descriptions, structured data and alt text.
- Google suggests sites that automatically generate content consider telling readers how the content was created where that helps them ("How" in Who/How/Why).
- Ecommerce: AI-generated images need IPTC `DigitalSourceType` `TrainedAlgorithmicMedia` metadata, and Merchant Center requires AI-generated product data to be labelled.
Disclosure patterns (pick per site policy):
- Footer note: "Drafted with AI assistance and reviewed, fact-checked and edited by <author>."
- Editorial policy page explaining how AI is and isn't used, linked from articles.
- No disclosure needed for spelling/grammar tools only (editorial judgement; check local law and platform rules, which can be stricter).

## Spam-policy guardrails (Google)
- **Scaled content abuse**: many pages generated mainly to manipulate rankings, not help users, however they're made (AI, templates, scraping, stitching). Signal: hundreds of near-identical articles targeting keyword variants.
- **Site reputation policy**: third-party content published on a host site mainly because of the host's ranking signals. Not a problem by itself (syndication, UGC, editorial columns are fine); the test is the host's editorial control and involvement.
- **Expired domain abuse**: buying an expired domain to publish unrelated low-value content.
- **Keyword stuffing, hidden text, link schemes, cloaking**: never.
If a client asks for any of these, decline and offer the compliant alternative.
