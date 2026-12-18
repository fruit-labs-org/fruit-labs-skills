# Presenting estimates

## Rules
- Lead with the range and the confidence: "77-82 person-days (50%-80% confidence)".
- Recommend the planning point (usually P80) and say why.
- Put assumptions and exclusions on the same page as the number; numbers travel without their caveats otherwise.
- State the scope baseline version and the re-estimate triggers.
- Status updates and client summaries: plain bullets, no tables, so they paste into messages. Detailed WBS tables belong in the estimate document.

## Assumptions template
| ID | Assumption | Owner (role) | Confirm by | Impact on estimate if false |
|---|---|---|---|---|
| A-01 | Client provides test data within 5 days of request | Client PM | Sprint 1 | +3 to +8 days delay per week late |
| A-02 | Payment provider sandbox available from day 1 | Tech lead | Kick-off | Integration task moves to P value |
| A-03 | One round of review per document, 5 working days each | Sponsor | Kick-off | Each extra round +2-4 days |
| A-04 | Team availability 80% to this project | Delivery lead | Weekly | Duration scales inversely |

## Exclusions template (be specific)
- Content creation and translation of marketing copy
- Data cleansing beyond the rules listed in TR-001
- Integrations other than those listed in section 3
- Hardware, licences, third-party subscriptions (priced separately as `<placeholder>`)
- Support after the 2-week hypercare period
- Changes after scope baseline v1.0 (handled via change requests)

## Cost presentation (placeholders)
```
Role            Effort (P50-P80, person-days)   Rate          Cost
Business analyst      12-14                     <BA rate>     effort x rate
Developer             48-51                     <Dev rate>    effort x rate
Tester                12-13                     <QA rate>     effort x rate
Non-labour            -                         <licences>    <placeholder>
```

## Client summary (pasteable bullets)
- Estimate: <P50>-<P80> person-days; we plan at P80
- Expected duration: <n>-<m> weeks with <team shape>, starting <date assumption>
- Cost: effort x agreed rates, plus <non-labour placeholders>
- Key assumptions: <A-01>, <A-02>
- Not included: <top exclusions>
- Valid for scope baseline <v1.0>; we re-estimate at <next gate>
- Decision needed: approve the estimate range by <date> so we can commit the plan

## Re-estimate triggers
- Scope change approved via change control
- A key assumption proves false
- Actuals deviate >15% from plan for two consecutive periods
- Each phase gate (requirements signed, design signed)
