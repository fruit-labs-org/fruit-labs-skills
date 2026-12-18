# Item analysis (classical test theory)

Run `scripts/item_analysis.py responses.csv` after the test. Interpret with judgement; statistics flag items to re-read, they don't decide.

## Indices

- **Difficulty p**: proportion who got the item right (0–1; higher = easier). UW ScorePak bands: easy ≥ 0.85, moderate 0.51–0.84, hard ≤ 0.50. For maximum discrimination, the ideal p sits between chance and 1.0: UW gives about 0.70 (5-option), 0.74 (4-option), 0.77 (3-option), 0.85 (true/false).
- **Discrimination r** (corrected item-total / point-biserial): correlation between getting the item right and the score on the *other* items. UW bands: good > 0.30, fair 0.10–0.30, poor < 0.10. Values rarely exceed 0.50. Negative = stronger students got it wrong more often → check the key, then the wording.
- **D (upper–lower)**: proportion correct in the top 27% minus the bottom 27% by total. Same reading as r; easier to explain to colleagues.
- **Option analysis**: count and mean score of those choosing each option. The key should attract the highest mean. A distractor with a higher mean than the key → possible second correct answer or miskey. A distractor nobody picks is not working.
- **KR-20** (Cronbach's alpha for 0/1 items): internal consistency of the whole test, 0–1. UW guidance: ≥ 0.90 excellent; 0.80–0.90 very good for a classroom test; 0.70–0.80 good; 0.60–0.70 somewhat low; 0.50–0.60 suggests revision (unless ≤ 10 items); ≤ 0.50 questionable. Short tests and narrow-ability groups lower it.

## Decision table

| Pattern | Likely cause | Action |
|---|---|---|
| r < 0, one distractor chosen by top scorers | Miskeyed | Fix key, rescore everyone |
| r < 0, options spread | Ambiguous or two answers | Accept both or drop item; rewrite |
| p > 0.95 | Too easy, or clue in item | Keep if it's an essential must-know; otherwise rewrite with better distractors |
| p < 0.30, r good | Hard but working | Keep; check it was taught |
| p < 0.30, r ≈ 0 | Not taught, or guessed | Drop from score; reteach |
| Distractor 0–1 pickers | Implausible | Replace with a real misconception |
| Low KR-20 | Too few items, mixed constructs, bad items | Add items per objective, fix flagged items |

## Cautions

- With fewer than ~30 students, indices swing a lot from one student; compare across sittings.
- High p on a mastery check is good news, not a bad item.
- Speeded tests (many unanswered at the end) distort late-item statistics; report blanks.
- Don't drop items just to raise KR-20 if they cover an important objective; fix them.
- Mastery/criterion-referenced tests care more about whether each objective is met than about spreading students out.

## Response CSV format

```
student,Q1,Q2,Q3
KEY,B,C,A
s01,B,C,D
s02,A,C,A
```
Or pre-scored: no KEY row, values 0/1. Use anonymous ids; never put student names into shared files.
