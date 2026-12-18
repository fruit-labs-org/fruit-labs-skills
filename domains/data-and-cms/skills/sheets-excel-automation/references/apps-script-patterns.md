# Google Apps Script patterns (checked 2026-12-18)

## Limits that shape the design (per user; see quotas page)
| Limit | Consumer | Workspace |
|---|---|---|
| Script runtime | 6 min / execution | 6 min / execution |
| Custom function runtime | 30 s | 30 s |
| Triggers | 20 / user / script | 20 / user / script |
| Trigger total runtime | 90 min / day | 6 h / day |
| Simultaneous executions per user | 30 | 30 |
| Email recipients / day | 100 | 1,500 |
| URL Fetch calls / day | 20,000 | 100,000 |
| URL Fetch response size | 50 MB / call | 50 MB / call |
| Properties value size / store | 9 KB / 500 KB | 9 KB / 500 KB |
Quotas reset 24 h after the first request. Budget: runs per day × average duration must fit the trigger runtime quota.

## Triggers
- **Simple** (`onOpen(e)`, `onEdit(e)`): no services needing authorisation, max 30 s, don't run in view/comment mode, don't fire on edits made by scripts or API (`Range.setValue()` doesn't trigger onEdit).
- **Installable** (time-driven, open, edit, change, form submit, calendar): can use authorised services; run as the account that created them; not visible to other accounts. Time-driven may fire anywhere in the chosen hour (consistent day to day).
- Install once, idempotently:
```javascript
function installTriggers() {
  const exists = ScriptApp.getProjectTriggers().some(t => t.getHandlerFunction() === 'nightlyJob');
  if (!exists) ScriptApp.newTrigger('nightlyJob').timeBased().everyDays(1).atHour(6).create();
}
```

## Batch I/O + lock + log
```javascript
const CFG = PropertiesService.getScriptProperties();   // keys like API_TOKEN set in Project Settings

function nightlyJob() {
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(30000)) { log_('nightlyJob', 0, 'SKIPPED', 'another run holds the lock'); return; }
  try {
    const ss = SpreadsheetApp.getActive();
    const src = ss.getSheetByName('responses');
    const values = src.getDataRange().getValues();          // one read
    const header = values.shift();
    const out = values.filter(r => r[0] !== '' && r[5] !== 'DONE').map(r => [r[0], r[2], r[3]]);
    if (out.length) {
      const dst = ss.getSheetByName('archive');
      dst.getRange(dst.getLastRow() + 1, 1, out.length, out[0].length).setValues(out);  // one write
    }
    log_('nightlyJob', out.length, 'OK', '');
  } catch (err) {
    log_('nightlyJob', 0, 'ERROR', String(err));
    throw err;                                               // still visible in Executions
  } finally {
    lock.releaseLock();
  }
}

function log_(action, rows, status, msg) {
  SpreadsheetApp.getActive().getSheetByName('log').appendRow([new Date(), action, rows, status, msg]);
}
```
- `tryLock(ms)` returns false on timeout; `waitLock(ms)` throws. Locks release automatically when the script ends, but release explicitly in `finally`.
- `getScriptLock()` = one at a time for everyone; `getDocumentLock()` = per document (null in standalone scripts); `getUserLock()` = per user.

## Staying under 6 minutes
```javascript
function processChunk() {
  const props = PropertiesService.getScriptProperties();
  let cursor = Number(props.getProperty('CURSOR') || 0);
  const start = Date.now();
  const data = SpreadsheetApp.getActive().getSheetByName('input').getDataRange().getValues();
  const results = [];
  while (cursor < data.length && Date.now() - start < 4.5 * 60 * 1000) {   // leave headroom
    results.push(transform_(data[cursor])); cursor++;
  }
  // write results in one setValues() here
  props.setProperty('CURSOR', String(cursor));
  if (cursor >= data.length) props.deleteProperty('CURSOR');   // done; a time trigger keeps calling until then
}
```

## External calls
- `UrlFetchApp.fetch(url, {method:'post', contentType:'application/json', payload: JSON.stringify(body), headers:{Authorization: 'Bearer ' + CFG.getProperty('API_TOKEN')}, muteHttpExceptions:true})`, then check `getResponseCode()`; retry with backoff on 429/5xx (max 3–5 tries).
- Cache slow lookups with `CacheService`.

## Maintainability
- Keep code in version control with clasp (`clasp clone`, `clasp push`) if the team uses git.
- Declare minimal OAuth scopes in `appsscript.json`.
- One `README` tab: triggers, owner, properties keys, how to pause.
