# llms.txt format (llmstxt.org proposal)

Served as Markdown at `/llms.txt` (site root). Order:
1. `# Name` (H1, the only required element)
2. `> Short summary` blockquote
3. Optional paragraphs/lists with no headings: how to read the files, key caveats
4. Zero or more `## Section` with lists: `- [Title](https://url): optional note`
5. `## Optional` section: links that can be skipped when context is short

## Practice
- Link public, canonical, 200 URLs; prefer pages that read well as plain text (a `.md` twin if you maintain one).
- Notes say what the page answers, not marketing.
- 10–40 links; keep it under a few KB.
- Add a review date in the intro or monthly checklist.
- Optional `llms-full.txt` (all key content in one file) is a convention some docs sites use; skip unless docs are large and stable.
- It does not block or allow crawlers and is not a documented ranking factor for major search engines. State this in the handover.
- Discovery hint: a `Link: </llms.txt>; rel="describedby"` header is shown in the spec's examples; optional.

## Lint rules in the script
H1 first; at most one H1; blockquote after H1 if present; sections are `##`; list items are markdown links (bare URLs and `*` bullets are flagged).
