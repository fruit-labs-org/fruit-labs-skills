# Glossary, style guide, TM and MT

## Termbase / glossary (`glossary.csv`)
```
term_id,source_term,part_of_speech,definition,context_example,do_not_translate,de-DE,fr-FR,ar-SA,forbidden_variants,status,notes
T001,workspace,noun,"A shared area where a team stores projects","Invite people to your workspace",no,Arbeitsbereich,espace de travail,مساحة العمل,"Workspace (de); espace (fr)",approved,
T002,Example Studio,proper noun,Product brand name,"Open Example Studio",yes,Example Studio,Example Studio,Example Studio,,approved,Never translate or transliterate
T003,sign in,verb,"Authenticate to an account","Sign in to continue",no,anmelden,se connecter,تسجيل الدخول,"einloggen (de)",approved,Use 'sign in' not 'log in' in source
```
How to build it fast:
1. Extract candidates: product nouns, UI actions, domain terms, repeated multi-word phrases from the source.
2. Keep 50–150 terms to start; add definitions and context, not just words.
3. Mark do-not-translate items (brand, product names, code identifiers).
4. In-market reviewer approves target terms; status `approved` before volume work.
5. Load into the TMS/CAT tool and MT engine glossary feature; turn on terminology QA.
6. Change requests go through one owner; TM is updated when terms change.

## Style guide per locale (`style-guide-<locale>.md`)
- Audience and formality (e.g. de: Sie for B2B, du for consumer apps; fr: vous by default).
- Tone words and examples of good/bad.
- Punctuation and typography (quotes « » vs „ " vs " "; French non-breaking spaces; capitalisation of titles: English title case is not used in most languages).
- Numbers, dates, currency: follow CLDR via code; in prose, the locale's conventions.
- Inclusive language policy for gendered languages.
- UI conventions: imperative vs infinitive for buttons (de often uses infinitive: "Speichern").
- What to do with English loanwords, abbreviations, measurement units.
- Legal/regulated wording: never paraphrase; flag to legal reviewer.

## Translation memory (TM)
- Segment-level store of approved source/target pairs; exchange format TMX.
- 100% / context matches still need a glance (context may differ); fuzzy matches need editing.
- Keep one master TM per language pair per domain; don't pollute it with raw MT or unrevised work.
- Update the TM after LQA corrections.

## Process structures

### Human translation (structure of ISO 17100)
1. Pre-production: scope, specifications (locale, audience, style guide, glossary, references, formats), qualified resources.
2. Translation by a qualified translator, who **checks** their own work.
3. **Revision** by a second qualified person comparing source and target (bilingual).
4. Optional **review** (monolingual, target-only, for domain fitness) and **proofreading** of the final layout.
5. Final verification and release; feedback and records.
ISO 17100 also specifies translator competences and qualification evidence. Buy/consult the standard for compliance claims.

### Machine translation + post-editing (structure of ISO 18587)
- ISO 18587 covers **full post-editing**: output comparable to human translation (accurate, terminology-consistent, grammatical, follows the style guide).
- **Light post-editing** ("understandable, accurate, not necessarily stylistically polished") is outside the standard's main requirements; use it only for low-risk, internal or clearly labelled content.
- Post-editor competences: translator competence plus MT knowledge.
- Evaluate MT on your own content first (a sample of 200–500 segments per language pair, scored by a reviewer) before committing; engines differ by language and domain.
- Feed glossary and do-not-translate lists to the engine; protect placeholders and tags.

### Decision guide
| Content | Path | Why |
|---|---|---|
| Legal, safety, medical, financial terms | Human translation + revision + legal/domain review | Liability; nuance |
| Marketing hero, slogans, ads | Transcreation by in-market copywriter | Literal fails |
| UI strings | Human or MT + full PE, with context and screenshots | Short strings are ambiguous |
| Help docs, blog | MT + full post-editing; human for top pages | Volume vs quality |
| User reviews, long tail, internal | Raw/light-PE MT, labelled | Low risk; disclose |

Note on reviewers and translators: record roles and qualifications in project docs, not personal contact details.
