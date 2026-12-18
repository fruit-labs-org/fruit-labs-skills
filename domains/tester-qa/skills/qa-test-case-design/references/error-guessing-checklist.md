# Error-guessing checklist

## Inputs
- Empty, only spaces, leading/trailing spaces, tabs, newlines
- Max length, max + 1, multi-byte (emoji, accented, CJK), right-to-left text
- Leading zeros, negative zero, very large numbers, decimals with comma vs point
- Special characters: `' " < > & ; -- /* */ %00` (expect safe handling, not errors)
- Copy-paste with hidden characters, autofill, password managers
- Same value twice (duplicate email, duplicate order number), case differences

## UI and flow
- Double click / double submit, Enter key submit, browser back/forward/refresh mid-flow
- Two tabs editing the same record; session expiry mid-form; logout in another tab
- Deep link to a step without the previous steps
- Keyboard only; zoom 200%; small screen 320 px wide
- Slow 3G / offline / request timeout; retry after failure

## Time and locale
- Time zone of user vs server, DST change day, end of month, 29 Feb, year end
- Date formats (DD/MM vs MM/DD), number formats, currency rounding
- Translations longer than English (German +30%)

## Data and state
- First use (no data), one item, many items (pagination boundary), deleted/archived items
- Permissions: lower role tries higher role URL directly
- Third-party failure: payment declined, webhook delayed or duplicated, email bounce

## Files
- 0-byte file, exact limit, limit + 1, wrong extension, renamed extension, huge dimensions image, filename with unicode/spaces
