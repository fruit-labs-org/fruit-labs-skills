# Formula patterns (Google Sheets and Excel)

## Which tool?
| Need | Use |
|---|---|
| Look up / filter / sort / dedupe, recalculates live | Formula (XLOOKUP, FILTER, SORT, UNIQUE) |
| Group/aggregate/reshape like SQL in Sheets | `QUERY` |
| Import, clean, combine files in Excel; repeatable steps | Power Query |
| Do something (email, move rows, call an API, schedule) | Apps Script / Office Script + Power Automate |
| > ~hundreds of thousands of rows, many editors, relational data | a database (see `business-sql-database-design`) |

Availability: XLOOKUP, FILTER, LET, LAMBDA, MAP, BYROW, QUERY, ARRAYFORMULA, VSTACK, HSTACK, TOCOL, REGEXMATCH/REGEXREPLACE are all in Google Sheets. Excel: XLOOKUP/FILTER/LET in Microsoft 365, 2021, 2024 (XLOOKUP not in 2016/2019); LAMBDA in Microsoft 365 and 2024. `QUERY` and `ARRAYFORMULA` are Sheets-only.

## Lookups
```
=XLOOKUP(A2, Customers!A:A, Customers!D:D, "not found")          // exact match is the default
=XLOOKUP(1, (Prices!A:A=A2)*(Prices!B:B=B2), Prices!C:C, "none")  // two-key lookup
=XLOOKUP(A2, Log!A:A, Log!C:C, , 0, -1)                           // last match (search last→first)
```
XLOOKUP args: `match_mode` 0 exact (default), -1 exact or next smaller, 1 exact or next larger, 2 wildcard; `search_mode` 1 first→last (default), -1 last→first, 2/-2 binary on sorted data.

## Filter and spill
```
=FILTER(Orders!A2:F, Orders!E2:E="Open", Orders!D2:D>=DATE(2026,1,1))      // Sheets: extra conditions = AND
=FILTER(Orders[#Data], (Orders[Status]="Open")*(Orders[Total]>100), "")    // Excel: * = AND, + = OR; "" avoids #CALC!
=SORT(UNIQUE(FILTER(A2:A, A2:A<>"")))
```

## LET for readable formulas
```
=LET(sales, Orders[Total], ret, Orders[Refund],
     net, SUM(sales) - SUM(ret),
     IF(net<0, "check refunds", net))
```
Excel LET allows up to 126 name/value pairs; the last argument is the result.

## LAMBDA (reusable functions)
Excel: define in Name Manager (Formulas → Name Manager, "Refers to"), e.g. name `CLEANSKU`:
```
=LAMBDA(s, UPPER(TRIM(SUBSTITUTE(s, " ", ""))))
```
then `=CLEANSKU(A2)`. A LAMBDA typed in a cell without being called returns `#CALC!`.
Sheets: Data → Named functions, or inline `=MAP(A2:A, LAMBDA(s, IF(s="",, UPPER(TRIM(s)))))`; helpers MAP, REDUCE, BYROW, BYCOL, SCAN, MAKEARRAY.

## Sheets: QUERY and ARRAYFORMULA
```
=QUERY(Orders!A1:F, "select B, sum(F) where E = 'Paid' group by B order by sum(F) desc label sum(F) 'Revenue'", 1)
=ARRAYFORMULA(IF(A2:A="",, B2:B*C2:C))        // whole-column calc, blank rows stay blank
=QUERY({Jan!A2:F; Feb!A2:F}, "select * where Col1 is not null")   // arrays use Col1, Col2…
```
QUERY pitfalls: a column's type is the majority type; minority values become null. Use `Col1` notation on array literals, letters on ranges. Pass the header count (third arg) explicitly.

## Cleaning helpers
```
=TRIM(CLEAN(SUBSTITUTE(A2, CHAR(160), " ")))     // NBSP-safe trim (Excel/Sheets)
=REGEXREPLACE(A2, "\D", "")                       // Sheets: digits only
=TEXT(A2, "yyyy-mm-dd")                           // display dates ISO
```

## Performance rules
- Avoid whole-column references inside thousands of copied formulas; use one spilling formula.
- Volatile functions (NOW, TODAY, RAND, INDIRECT, OFFSET) recalc on every change; keep them to single cells.
- `IMPORTRANGE` chains across many files get slow and fragile; consolidate with a script or Power Query on a schedule.
