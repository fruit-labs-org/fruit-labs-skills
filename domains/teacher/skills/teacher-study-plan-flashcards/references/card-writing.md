# Card-writing rules

Adapted from long-standing spaced-repetition practice (Wozniak's "20 rules of formulating knowledge" is the classic source) and the Anki manual.

1. **Understand before you memorise.** Card only what you can already explain.
2. **Build on basics.** Card foundations first; advanced cards fail without them.
3. **Minimum information.** One fact per card. Small cards are reviewed fast and fail independently.
4. **One unambiguous answer.** If two answers are correct, add context to the prompt.
5. **Context in the prompt.** Prefix with a scope: "Biology / cell: site of protein synthesis?".
6. **Cloze for sentences and lists in context.** "The {{c1::mitochondrion}} is the site of {{c2::aerobic respiration}}." Each c-number becomes its own card.
7. **Avoid sets and enumerations.** Don't ask "List the 7 …". Use overlapping cloze (one item hidden, others shown), or a mnemonic card plus a card per item.
8. **No yes/no or true/false cards.** 50% guessable; learn little.
9. **Use images where the knowledge is visual** (anatomy, maps, diagrams) with image occlusion.
10. **Use mnemonics and examples** in the back or an extra field for hard items.
11. **Personalise.** Link to your own examples; recall is easier.
12. **Reverse only when you need both directions** (vocabulary yes; definitions usually no).
13. **Avoid interference.** Similar cards confuse each other: make the difference explicit ("unlike X, Y …").
14. **Keep backs short.** Long backs mean you are grading "roughly right". The converter warns above 40 words.
15. **Source and date** for facts that change (statistics, laws, prices excluded): tag with the year.

## Bad → good

| Bad | Good |
|---|---|
| Q: Mitochondria? A: Powerhouse of the cell, aerobic respiration, has own DNA, double membrane | Q: Cell / organelle: site of aerobic respiration? A: mitochondrion · Q: Mitochondria contain their own ___? A: DNA (circular) |
| Q: List the causes of WWI. | Cloze: "Main causes of WWI (MAIN): {{c1::Militarism}}, {{c2::Alliances}}, {{c3::Imperialism}}, {{c4::Nationalism}}" |
| Q: Is DNA a double helix? A: Yes | Q: Shape of the DNA molecule? A: double helix |
| Q: Define osmosis (textbook paragraph on back) | Cloze: "Osmosis is the net movement of {{c1::water}} across a {{c2::partially permeable membrane}} from a {{c3::dilute}} to a more concentrated solution" |
| ES: casa / EN: house (no context) | Cloze: "Vivo en una {{c1::casa}} grande. (house)" |

## CSV format for the converter

```
front,back,tags,deck
"Cell / organelle: site of aerobic respiration?",Mitochondrion,bio::cells,Biology::Cells
```
- Quote fields containing commas, quotes or newlines; double inner quotes (`""`).
- Tags: space-separated; use `::` for hierarchy (`bio::cells`).
- For Cloze: put the cloze text in `front`, optional extra in `back`, run with `--notetype Cloze`.

## Card count sanity check

Roughly estimate daily review load before committing to a deck size, and measure your actual seconds per card in week one. Lower new cards per day when reviews exceed the time budget.
