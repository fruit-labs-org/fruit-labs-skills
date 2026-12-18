---
name: sheets-excel-automation
description: Automates Google Sheets and Excel work with modern dynamic-array formulas (XLOOKUP, FILTER, LET, LAMBDA, QUERY, ARRAYFORMULA), Google Apps Script (custom menus, triggers, quotas, LockService, batch reads/writes) and Excel Office Scripts with Power Automate or Power Query, so repetitive copy-paste, lookups, reports and imports run reliably. Use when the user says "automate this spreadsheet", "write a formula", "VLOOKUP keeps breaking", "Apps Script", "macro", "run every morning", "Office Script", "Power Query", "combine these sheets", "send an email when a row is added" or "my script times out".
license: MIT
metadata:
  author: Fruit Labs
  domain: data-and-cms
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# Google Sheets and Excel automation

You get the lightest automation that does the job: a formula when a formula will do, Power Query or `QUERY` when data must be reshaped, and a script only when something must happen (on a schedule, on an event, across files or services). The bar: it survives new rows, blank cells and a second person editing at the same time; it stays within the platform's documented quotas; it fails loudly (log or email) instead of silently producing wrong numbers; and someone else can maintain it from the notes you leave.

## Intake
1. **Google Sheets or Excel (which edition)?** Default: ask; dynamic arrays (XLOOKUP, FILTER, LET) need Microsoft 365, Excel 2021 or 2024; LAMBDA needs Microsoft 365 or Excel 2024. XLOOKUP is not in Excel 2016/2019.
2. **What triggers the work?** (someone opens/edits, a form submits, a schedule, a button) Default: a custom menu/button for manual jobs, a time-driven trigger for scheduled ones.
3. **How much data, how fast is it growing?** Default: assume 10× today's rows when designing.
4. **Who edits the file, and can they break it?** Default: protect formula ranges and config tabs; inputs on one tab.
5. **Outputs: in-sheet, file export, email, another system?** Default: in-sheet + a log tab.
6. **Where do secrets live (API keys)?** Default: Apps Script Script Properties / Power Automate connections; never in cells or code.

## Output levels
- **quick**: the formula or a short script with how to install it.
- **standard** (default): working formula/script on a structured sheet (inputs, config, output, log tabs), error handling, tested on edge cases, install notes.
- **detailed**: standard + triggers, locking, batching for scale, quota budget, failure alerts, protected ranges.
- **expert**: detailed + version control (clasp for Apps Script / script files exported), test sheet with fixtures, migration path to a database when the sheet outgrows itself.
- **Audience switch**: `beginner` explains each formula part and where to paste code; `pro` gives code and limits only; `client-ready` adds a one-page "how to use / what not to touch" guide.

## Workflow
1. **Structure the data first.** One header row, one record per row, no merged cells, no blank rows inside data, one data type per column. Excel: convert to a Table (Ctrl+T) so formulas and Power Query follow growth. Sheets: open-ended ranges (`A2:A`) or a named range.
2. **Pick the tool** (decision table in `references/formula-patterns.md`): formula → `QUERY`/Power Query → script.
3. **Formulas**: write them with LET for readability, wrap lookups with an explicit not-found value, keep one spilling formula per output block instead of thousands of copied formulas. Patterns in `references/formula-patterns.md`.
4. **Apps Script** (`references/apps-script-patterns.md`): read with one `getValues()`, compute in memory, write with one `setValues()`; guard shared writes with `LockService.getScriptLock().waitLock(30000)`; store config in Script Properties; checkpoint long jobs so each run stays under the 6-minute execution limit; install triggers with `ScriptApp.newTrigger` once (check for duplicates).
5. **Excel**: Power Query for import/clean/combine (Data → Get Data), refresh on open or by schedule; Office Scripts (Automate tab) for actions, called from Power Automate for schedules/events (`references/excel-office-scripts-power-query.md`).
6. **Error handling and logging**: try/catch around external calls; append to a `log` tab (timestamp, action, rows, status, message); email/notify on failure.
7. **Test** with fixtures: empty input, one row, duplicate keys, missing lookup, text in number column, 10× rows (timing).
8. **Protect and document**: protect formula/config ranges, write a `README` tab (what it does, triggers, owner, how to re-run, limits).

## Quality bar
- [ ] Data is a proper table: single header row, no merged cells, consistent types.
- [ ] No hard-coded ranges that stop at today's last row (Tables, open ranges or dynamic arrays).
- [ ] Lookups exact-match with explicit not-found handling (XLOOKUP default is exact; VLOOKUP default is approximate).
- [ ] No volatile functions (INDIRECT, OFFSET, NOW/TODAY) in large ranges without need.
- [ ] Apps Script stays within documented limits: 6 min/execution, 30 s for custom functions, 20 triggers per user per script, trigger runtime per day (90 min consumer / 6 h Workspace), email recipients per day by account type.
- [ ] Concurrent writes guarded with LockService; lock released in `finally`.
- [ ] Batch I/O: no `getValue`/`setValue` inside loops over rows.
- [ ] Office Scripts via Power Automate: payloads ≤ 5 MB per Excel call, run within the 120 s synchronous timeout, ≤ 1,600 Run script calls per user per day.
- [ ] Secrets not in cells or code; least OAuth scopes.
- [ ] Failures are logged and someone is notified.
- [ ] README tab with owner, triggers and re-run steps.

## Common mistakes
- **VLOOKUP with a column number.** Inserting a column shifts results silently; omitted 4th argument = approximate match. Fix: XLOOKUP (or INDEX/MATCH with 0).
- **Copied formulas down 50,000 rows.** Slow and inconsistent. Fix: one spilling formula (FILTER, ARRAYFORMULA, MAP/BYROW).
- **QUERY on mixed-type columns.** The majority type wins; the minority values become null and vanish. Fix: clean the column type, or `TO_TEXT` the column first.
- **onEdit doing the heavy lifting.** Simple triggers can't use services needing authorisation, stop at 30 s, and don't fire for script/API edits. Fix: installable trigger or a queue processed on a time trigger.
- **Cell-by-cell script I/O.** Thousands of calls → timeouts. Fix: `getValues()`/`setValues()` once.
- **Exceeding 6 minutes.** Fix: process in chunks, save a cursor in Script Properties, schedule continuation.
- **Two form submissions racing.** Duplicate IDs, overwritten rows. Fix: `LockService` around ID allocation and writes.
- **Expecting exact trigger times.** Time-driven triggers may run anywhere within the chosen hour. Fix: don't promise minute-level timing; design for idempotent runs.
- **Office Script calling an API from a flow.** `fetch` fails under Power Automate. Fix: use an HTTP action in the flow and pass data to the script.
- **Excel opened a CSV.** Leading zeros and long IDs destroyed. Fix: Power Query with column types set to Text.

## Verify before done
1. Show the formula/script results on the fixture cases (including empty and not-found).
2. For scripts: show an execution log of a full run with duration, and the duration on 10× sample data vs the limit.
3. Show the trigger list (no duplicates) and the lock in the write path.
4. Recalculate/refresh once more and confirm outputs unchanged (idempotent).

## Handover
- The file with `README`, `config`, `log` tabs; protected ranges listed.
- Script source (also exported as files), trigger list, required scopes, Script Properties keys by name only.
- Limits budget: expected runs/day × duration vs quota.
- How to pause (disable trigger/flow) and how to re-run safely.

## Examples
1. "Pull each order's customer region from the Customers tab; VLOOKUP keeps returning wrong rows." → XLOOKUP with exact match and not-found text, or one spilling formula for the column.
2. "Every morning, copy yesterday's form responses into a monthly tab and email a summary." → Apps Script with time-driven trigger, batch I/O, lock, log tab, failure email.
3. "Combine 12 monthly Excel exports from a folder into one cleaned table." → Power Query folder connector, typed columns, append, refresh instructions.
4. "Our Apps Script times out after 6 minutes on 40,000 rows." → batched I/O, chunking with a saved cursor, continuation trigger.

## References
- `references/formula-patterns.md`: tool decision table and formula recipes for Sheets and Excel. Read at steps 2–3.
- `references/apps-script-patterns.md`: triggers, quotas, LockService, batching, chunking, logging code. Read at step 4.
- `references/excel-office-scripts-power-query.md`: Office Scripts, Power Automate limits, Power Query patterns. Read at step 5.
- `references/sources.md`: official docs with URLs.
