# Market sizing: TAM, SAM, SOM

## Definitions (state them in the report)
- **TAM** (total addressable market): yearly revenue if every potential buyer with the need bought your kind of offer at your price model.
- **SAM** (serviceable available market): the part of TAM your product, language, regulation and channels can actually reach.
- **SOM** (serviceable obtainable market): what you can realistically win in a stated period (3–5 years), limited by competition and your capacity.

## Bottom-up (primary)
```
TAM = (# buyers with the need) × (price per purchase) × (purchases per year)
SAM = TAM × (% in reachable geography/segment/channel)
SOM = min( SAM × (realistic share), capacity-limited revenue )
capacity-limited revenue = (# sales people or channel slots) × (deals per period) × (deal value) × periods
```
Use counts that come from official sources where possible: business registers, census, licensing bodies, trade associations.

## Top-down (cross-check)
```
TAM_td = (industry total from a source) × (% matching your offer definition)
SAM_td = TAM_td × (% in your geography and segment)
```

## Worked example: EXAMPLE NUMBERS, FAKE
Scheduling software for small clinics in one country.
- Clinics registered: 10,000 (Assumption, replace with an official count)
- Price: 100 per month → 1,200 per year (Assumption, from the planned price)
- TAM = 10,000 × 1,200 = 12,000,000 per year
- SAM: 60% have fewer than 10 staff and work in the supported language → 7,200,000
- SOM (year 3): 2 sales reps × 8 deals per month × 36 months = 576 clinics, less 20% churn → about 460 clinics × 1,200 = 552,000 per year (about 7.7% of SAM, which you then defend against share benchmarks)

## Sanity checks
- [ ] Units are the same across all three: revenue per year, one currency, one reference year.
- [ ] SOM ÷ SAM is plausible for the category and stage. Ask "who has done this share in N years?"
- [ ] Bottom-up and top-down are within about 3×, or the difference is explained.
- [ ] A sensitivity table on the 2 biggest drivers (for example price ±30% and adoption ±50%) is shown at the expert level.
- [ ] The growth rate (CAGR) has a source and a time window. Don't stack several optimistic growth rates.

## Evidence grades
- **A**: official statistics, regulators, audited filings.
- **B**: trade bodies, analyst firms (always note the definition and the year).
- **C**: press, blogs, vendor marketing. Use these only for qualitative points or when labelled.
