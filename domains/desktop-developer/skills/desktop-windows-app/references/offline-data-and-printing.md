# Offline data and printing

## SQLite for a desktop app

- Location: `%LOCALAPPDATA%\<Vendor>\<App>\data.db` (per-user) or `%PROGRAMDATA%\<Vendor>\<App>\` (all users; set ACL on install).
- On open:
```sql
PRAGMA journal_mode = WAL;     -- readers don't block the writer
PRAGMA foreign_keys = ON;      -- off by default per connection
PRAGMA busy_timeout = 5000;    -- ms
PRAGMA synchronous = NORMAL;   -- safe with WAL, faster than FULL
```
- Schema version: `PRAGMA user_version`. Migrations are numbered files applied in a transaction at startup. Back up before migrating.
- Backups: use the SQLite online backup API or `VACUUM INTO 'backup-YYYYMMDD.db'` (consistent copy while the app runs). Never copy the `.db` file alone while WAL has pending pages. Keep 7 daily + 4 weekly; offer "Export backup" to a USB/cloud folder.
- Money: store integer minor units (cents/paise) or `TEXT` decimals, never floating point.
- Encryption at rest (if laptops can be lost): SQLCipher or OS-level BitLocker; key in Windows DPAPI/Credential Manager, not in config files.
- Multi-PC on a LAN: don't share the SQLite file over SMB. Run one "server" PC with a small API + DB, or use a hosted Postgres with an offline queue.

## Sync (when there is a server)

- Local write first, enqueue change (`outbox` table with id, entity, payload, created_at, attempts).
- Background worker pushes with exponential backoff; server is idempotent on a client-generated UUID.
- Conflicts: last-write-wins per field for simple apps; for money/stock, server-authoritative with clear user messages.
- UI: a status chip (Synced / Offline / Syncing with spinner / Error with retry).

## Reports and PDFs

| Stack | Recommended | Notes |
|---|---|---|
| .NET (WPF/WinUI) | QuestPDF (check its licence tier for commercial use) | Code-first layout, fonts embedded |
| WebView2 / HTML | `CoreWebView2.PrintToPdfAsync` | Use print CSS (`@page { size: A4; margin: 12mm }`) |
| Electron | `webContents.printToPDF({ pageSize: 'A4', printBackground: true })` | Hidden window with the report HTML |
| Tauri | Render HTML report, print via webview `window.print()`, or generate PDF in Rust (e.g. `printpdf`) | Test per OS |

Rules:
- Dedicated report layout, not a screenshot of the UI.
- Header with business details, document number, date; footer with page X of Y.
- Repeat table headers on each page (`thead { display: table-header-group }` in HTML).
- Totals calculated from the database, not from the rendered table.
- Tax invoices/receipts: required fields depend on the country; get the user's accountant to confirm the template.

## Printing

- Normal printers: open the system print dialog with a PDF/XPS preview; remember the last printer per document type.
- Silent printing (kiosk/POS) only when the user asks for it; make the target printer a setting.
- Thermal receipt printers (58 mm ≈ 32 chars, 80 mm ≈ 42–48 chars per line at the default font): either the vendor Windows driver with a narrow page size, or raw ESC/POS bytes to the printer queue. Set the code page; test currency symbols and local scripts; add cut command at the end.
- Always provide "Save as PDF" as a fallback when no printer is connected.
