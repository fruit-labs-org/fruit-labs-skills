# Excel: Office Scripts, Power Automate, Power Query (checked 2026-12-18)

## When to use which
| Need | Use |
|---|---|
| Import/clean/combine files, databases, web data; repeatable | Power Query (Data → Get Data) |
| Act on the workbook (format, move rows, build a report sheet) | Office Script (Automate tab) |
| Run on a schedule/event, email, talk to other services | Power Automate flow calling "Run script" |
| Desktop-only legacy automation | VBA (not available in Excel on the web; avoid for new work that must run in the cloud) |

## Office Scripts requirements and limits
- Business/education: Excel on the web, Excel for Windows (version 2210+), or Excel for Mac; OneDrive for Business; qualifying Microsoft 365 licence; admin may disable the feature.
- Excel calls from a script: request/response ≤ 5 MB; a range ≤ 5 million cells. Error "The response payload size has exceeded the limit" → process in smaller ranges.
- Power Automate: ≤ 1,600 Run script calls per user per day (resets 00:00 UTC); 120 s timeout for synchronous operations; Run script parameters ≤ 30,000,000 bytes.
- `fetch` does not work when the script runs from Power Automate; use the flow's HTTP actions instead.
- Workbooks saved in ISO strict Open XML format fail with "BadGateway" in Run script; save as standard .xlsx.

## Office Script pattern (TypeScript)
```typescript
function main(workbook: ExcelScript.Workbook, rows: string): string {
  const data: (string | number)[][] = JSON.parse(rows);     // passed in from the flow
  const sheet = workbook.getWorksheet("archive") ?? workbook.addWorksheet("archive");
  const table = sheet.getTables()[0];
  if (!table) throw new Error("archive table missing");
  // add in batches to stay under payload limits
  const BATCH = 1000;
  for (let i = 0; i < data.length; i += BATCH) {
    table.addRows(-1, data.slice(i, i + BATCH));
  }
  return `added ${data.length}`;
}
```
- Read with `getValues()` on a whole range/table once; avoid per-cell calls in loops (each is a round trip).
- Return a summary string so the flow can log/email it.

## Power Query patterns
- **Folder of monthly files**: Get Data → From Folder → Combine & Transform; set every column type explicitly (IDs, postcodes, SKUs as Text before any other step).
- **Unpivot** months-as-columns into rows (Transform → Unpivot Other Columns) so the data is one record per row.
- **Merge queries** = lookups/joins; choose join kind deliberately (Left Outer keeps all of the main table; check row counts before/after).
- **Query folding**: with database sources, keep filter/remove-columns steps early so they run at the source; CSV/Excel don't fold. In Power Query Online, folding indicators show which steps fold; "View Native Query" shows the SQL when the connector supports it.
- **Parameters** for file paths/dates instead of hard-coded values; refresh on open or via a schedule in the service.
- Load to a Table (not a pivot of raw data) when people also use formulas on it.

## Pitfalls
- Changed Type step auto-added on import guesses wrong (IDs → numbers). Edit it.
- Privacy levels block combining sources; set them deliberately (not "Ignore" on sensitive data).
- Renaming a source column breaks later steps; reference columns by a stable rename step at the top.
