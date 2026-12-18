# AI tools training: safe-use module

This is information and structure for training, not legal advice. The client's legal, privacy and security owners must confirm the rules for their organisation.

## Framework context (checked 2026-12-18)

| Framework | What it means for a workshop |
|---|---|
| **EU AI Act, Article 4: AI literacy** | Providers and deployers of AI systems must take measures to support AI literacy among their staff and others who operate or use AI systems on their behalf, taking into account their technical knowledge, experience, education, training and the context of use. It **applied from 2 February 2025**. National market surveillance authorities **supervise and enforce from 2 August 2026**. The **Digital Omnibus on AI** (proposed 19 Nov 2025) amended Article 4, in force from mid-July 2026: the obligation stays with providers and deployers, but no specific level is mandated; the Commission and Member States support it, and the AI Board issues recommendations. **No certificate is required**; internal records of training are enough. Deployers of **high-risk** systems still have to train staff for human oversight. |
| **NIST AI RMF 1.0** (Jan 2023) | Voluntary framework with four functions: Govern, Map, Measure, Manage. Useful to structure the client's policy conversation. NIST posted a draft 2.0 revision on 9 Dec 2026 for comment (until 8 Feb 2027); check its status before citing it. |
| **NIST AI 600-1, Generative AI Profile** (26 Jul 2024) | Companion profile for generative AI risks; good source for risk examples in training. |
| **ISO/IEC 42001:2023** | Certifiable AI management system standard. If the client is certified or working toward it, align the training records with their AIMS. |
| **UK NCSC guidance on public LLMs** | Don't include sensitive information in queries to public LLMs, and don't submit queries that would cause problems if made public. Providers may store queries and use them to develop models. |
| **OWASP Top 10 for LLM Applications 2025** | Mainly for builders, but useful examples for staff: prompt injection, sensitive information disclosure, misinformation. |

Say "supports your Article 4 AI-literacy measures". Never say "AI Act certified".

## Module outline (60–90 min inside a longer workshop)

1. **What these tools are** (10 min): they predict likely text from patterns; they don't look things up unless connected to search or documents; they can be fluent and wrong. Live demo: ask for a citation or a specific statistic, then check it.
2. **Our rules** (15 min): the client's policy in one slide: approved tools and account types, what's allowed, what's not, who to ask, how to report a mistake.
3. **Data classes** (15 min + exercise): use the table below; run the sorting exercise.
4. **Prompt patterns** (20 min + lab).
5. **Verify every output** (15 min + lab).
6. **Bias, IP and disclosure** (10 min): check outputs for unfair assumptions; respect copyright and licences; follow the client's rule on disclosing AI-generated content; never use AI alone to make decisions about people.
7. **Incident reporting** (5 min): "I pasted something I shouldn't have" → report at once to <role/channel>; no blame for fast reporting.

## Data classes (adapt to the client's policy)

| Class | Examples | Public AI tool (consumer) | Approved business AI tool | Never |
|---|---|---|---|---|
| Public | Published web pages, press releases | OK | OK | |
| Internal | Internal process docs, non-sensitive drafts | No | Per policy | |
| Confidential | Contracts, financials, unreleased plans, source code, client documents | No | Only if policy allows and the tool has the right data controls | If policy says so |
| Personal data | Names + contact details, HR data, customer records | No | Only with a lawful basis + policy approval; minimise or anonymise | Special-category data unless explicitly approved |
| Secrets | Passwords, API keys, tokens, access codes | No | No | Always never |

**The never-paste list (participant card):** passwords and keys · customer or employee personal data · client confidential documents · unreleased financials or plans · anything you'd not post publicly, unless the approved tool and the policy explicitly allow it.

## Prompt patterns

| Pattern | Template | Use for |
|---|---|---|
| Role–Context–Task–Format | "You are a <role>. Context: <sanitised background>. Task: <what>. Format: <bullets/table/length>. Audience: <who>." | Most drafting |
| Give examples (few-shot) | "Here are 2 examples of the style: … Now write …" | Consistent tone/format |
| Constraints | "Use only the text below. If the answer isn't in it, say 'not found'." | Summaries of provided docs |
| Step-by-step + check | "List your assumptions first, then answer, then list what I should verify." | Analysis, plans |
| Critique and improve | "Here's my draft. List 5 weaknesses, then rewrite it." | Editing |
| Ask me questions | "Before answering, ask me up to 5 questions you need." | Vague tasks |
| Decompose | Break a big job into steps; one prompt per step | Long documents, workflows |

## Verify checklist (every output)

- [ ] Facts, numbers, dates and names checked against a primary source
- [ ] Citations exist and say what is claimed (open them)
- [ ] Code runs and is reviewed; no secrets added; licences OK
- [ ] Nothing confidential or personal appears that shouldn't
- [ ] Tone and claims fit the brand and the law (no invented promises)
- [ ] A human owns the final decision and the sign-off

## Labs

1. **Data sorting (10 min):** 12 cards with synthetic examples → sort into allowed / anonymise first / never. Debrief the grey areas.
2. **Prompt upgrade (25 min):** 5 weak prompts for role tasks → rewrite them with the patterns → compare outputs in the approved tool.
3. **Spot the hallucination (20 min):** an AI output with 4 planted errors (wrong date, invented source, wrong number, overclaim) → find and fix them with sources.
4. **Spot the leak (10 min):** a prompt that contains hidden personal or confidential data → find it and rewrite it safely.
5. **Own-task capstone (30–45 min):** a real but sanitised task from their role → prompt → verify → a short note on what was checked.
6. **(Advanced) Indirect prompt injection demo (10 min):** a document containing hidden instructions changes the assistant's behaviour → lesson: treat pasted content and connected sources as untrusted.

## Interim rules page (when the client has no policy)

Deliver as a draft for the client's legal/IT review, not as policy:

```markdown
# Interim AI-use rules (draft for review by <client> legal/IT)
1. Use only these tools: <approved list>, with company accounts.
2. Never enter: passwords/keys, personal data, client confidential info, unreleased financials.
3. Check every output before you use it; you're responsible for what you send.
4. Don't use AI alone for decisions about people (hiring, performance, credit).
5. Mark AI-assisted content where <rule>.
6. Report mistakes to <role/channel> at once.
Review date: <date>
```
