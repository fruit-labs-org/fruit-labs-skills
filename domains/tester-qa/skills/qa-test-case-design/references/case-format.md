# Test case format

## Fields
| Field | Rule |
|---|---|
| ID | `TC-<area>-<nnn>`, stable, never reused |
| Title | Behaviour under test: "Login locks account after 5th wrong password" |
| Requirement | `REQ-07` (one or more) |
| Priority | P1 / P2 / P3 |
| Technique | EP, BVA, DT, ST, PW, EG |
| Preconditions | State and data needed: "User `qa-lock@example.com` exists, 0 failed attempts" |
| Steps | Numbered, one action each, user-visible names |
| Test data | Exact values |
| Expected result | Observable: message text, state, saved record, HTTP status, email sent |
| Type | positive / negative |
| Automate? | yes / no / later (reason) |

## Example
- ID: TC-AUTH-014 · Req: REQ-07 · P1 · ST · negative
- Preconditions: account `qa-lock@example.com` active, 4 failed attempts in the last 15 minutes
- Steps: 1. Open `/login` 2. Enter the email 3. Enter password `Wrong-pass-999` 4. Select "Sign in"
- Expected: message "Your account is locked for 15 minutes" shown and announced (role=alert); login with the correct password is refused until 15:00 has passed; one lockout email sent

## CSV columns (import-friendly)
`id,title,requirement,priority,technique,type,preconditions,steps,test_data,expected,automate`
Quote fields containing commas or newlines; separate steps with ` | ` inside one field if the tool can't take newlines.

## Gherkin variant
```gherkin
@REQ-07 @P1
Scenario Outline: Password length is validated
  Given I am on the sign-up page
  When I enter a password of <length> characters
  Then I see "<message>"

  Examples:
    | length | message                      |
    | 11     | Use at least 12 characters   |
    | 12     | (no error)                   |
    | 64     | (no error)                   |
    | 65     | Use 64 characters or fewer   |
```

## Traceability matrix
| Requirement | Cases | Last result | Defects |
|---|---|---|---|
| REQ-07 | TC-AUTH-010..016 | 6 pass, 1 fail | BUG-231 |
| REQ-08 | (none) | GAP | |
