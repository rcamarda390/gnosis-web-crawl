---
title: "Cursor Sync and Import"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/cursor-sync
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Cursor Sync and Import."
relates_to:
---

# Cursor Sync and Import

> Source: https://codeburn.app/docs/cursor-sync · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Cursor Sync and Import.

Cursor usage from Cursor's own records instead of local estimates.

The Cursor files on your disk do not hold every token Cursor billed, so CodeBurn estimates Cursor spend from them, and marks it with ~ (see [Estimated costs](by-subject/codeburn/general/codeburn-estimated-costs.md)). Cursor's usage export, the CSV behind Export CSV at cursor.com/dashboard/usage, has one row per usage event with the tokens and cost Cursor recorded. Importing it replaces the local estimates for the time it covers.

## Automatic sync

CodeBurn downloads your own usage export from cursor.com with the login the Cursor app keeps on your machine, and merges it in. It runs at most once an hour. Nothing is uploaded: the export is stored on your machine.

- Status: the desktop Plans section shows the last outcome, for example "Synced from cursor.com 12m ago", "Cursor login expired, open Cursor to sign in again", or "Couldn't reach cursor.com, will retry".
- Switch: Sync Cursor usage from cursor.com in desktop Settings, and in the macOS menu bar and Windows tray settings. You can also set"cursorSync": false in ~/.config/codeburn/config.json, or CODEBURN_CURSOR_SYNC=0 in the environment.

The export replaces local estimates for the Cursor IDE and the Cursor Agent CLI, which bill the same account. Grok Bot runs on Cursor's servers too: its local figures are replaced only when the export holds Grok Bot events.

## Import a CSV

```
codeburn import cursor ~/Downloads/usage-events.csv
codeburn import cursor usage.csv --from 2026-09-01 --to 2026-09-30
codeburn import cursor --sync      # download from cursor.com now
codeburn import cursor --remove    # go back to local estimates
```

| Flag | Description |
| --- | --- |
| --from <date> / --to <date> | The range the export covers (a date, an ISO time or epoch milliseconds). By default, the first and last event's local day. |
| --sync | Download the export from cursor.com now, with the Cursor app's login. Takes no file. |
| --remove | Delete the imported usage. Local estimates come back for the days it covered. |

The import prints how many events were added and skipped, the range it covers, and the tokens. Importing the same file again adds nothing new. If automatic sync is on,--remove only lasts until the next sync, within the hour.

## Enterprise seats

Cursor Enterprise team seats report no individual usage meter. For them, the Cursor quota reads the team on-demand meter and shows it as Team on-demand. See [Quotas](by-subject/codeburn/general/codeburn-quotas.md).

## What stays estimated

Days the export does not cover keep the local estimate. codeburn overview says how much of the period's Cursor spend is still priced from local files rather than from Cursor's bill.
