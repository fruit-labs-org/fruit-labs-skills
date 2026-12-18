# Gherkin guide (valid syntax + style)

## Keywords (Cucumber Gherkin reference)
Primary: `Feature`, `Rule` (Gherkin 6+), `Example` / `Scenario`, `Given`, `When`, `Then`, `And`, `But`, `*`, `Background`, `Scenario Outline` / `Scenario Template`, `Examples` / `Scenarios`.
Secondary: `"""` doc strings, `|` data tables, `@` tags, `#` comments.

Rules that break parsing or meaning:
- One `Feature` per file, first keyword (tags and comments may precede it).
- `Scenario Outline` needs one or more `Examples` tables; `<placeholder>` names must match column headers.
- Only one `Background` per `Feature` or per `Rule`. A Rule's Background runs after the Feature's Background.
- Comments only at the start of a line (`#`), never trailing after a step.
- Free text after `Feature:`, `Rule:`, `Scenario:` lines is a description and is allowed.
- Tags go on the line(s) above Feature, Rule, Scenario, Scenario Outline or Examples.

## Skeleton
```gherkin
@area
Feature: <capability in business words>
  <optional: As a / I want / So that>

  Background:
    Given <state every scenario in this feature needs>

  Rule: <one business rule>

    Scenario: <one behaviour, concrete>
      Given <context>
      When <one action or event>
      Then <observable outcome>
      And <another outcome>

    Scenario Outline: <behaviour across data>
      Given <context with <param>>
      When <action>
      Then <outcome with <result>>

      Examples:
        | param | result |
        | ...   | ...    |
```

## Style rules
- Declarative over imperative: say what, not which button.
- Third person or a named role ("the approver"), consistent within a feature.
- Given = past/present state, not actions the user performs now.
- One When per scenario. Then checks outcomes the user or another system can observe, not internal DB rows (unless the audience is technical and it's an integration contract).
- Concrete values: amounts, dates, counts, messages. Use boundary values: limit-1, limit, limit+1.
- Keep scenarios under ~8 steps. Long = multiple behaviours or hidden setup.
- Scenario titles describe the rule outcome: "Refund over 500 needs supervisor approval", not "Test 3".
- Data tables for structured input; doc strings for long text (email bodies, JSON payloads).

## Anti-patterns and fixes
| Smell | Fix |
|---|---|
| `When I click "Submit" And I wait 2 seconds` | `When the customer submits the order` |
| `Then it works` | Name the observable result and value |
| Many When/Then pairs | Split into scenarios |
| Background with 10 steps | Move to scenarios or a step that sets a named state |
| Outline with one Examples row | Plain Scenario |
| "should" in Then | Use plain present tense: "Then the order status is 'paid'" |

## Rule-style bullets (when not automating)
```
AC1 Given <context>, when <action>, then <result>.
AC2 <rule statement with concrete value>.
AC3 Error: <condition> -> <message/behaviour>.
```
