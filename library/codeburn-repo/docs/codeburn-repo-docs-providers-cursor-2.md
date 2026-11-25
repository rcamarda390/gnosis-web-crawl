---
title: "Cursor: Importing Cursor's own usage export (cont. 1)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/cursor.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Cursor: Importing Cursor's own usage export (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-cursor.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-cursor-3.md
---

# Cursor

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/cursor.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Cursor: Importing Cursor's own usage export (cont. 1).

## Importing Cursor's own usage export (cont. 1)

- Where it lives. Events are stored in ~/.cache/codeburn/imports/cursor-usage.v1.json (or $CODEBURN_CACHE_DIR), beside the daily cache, and never swept. Re-importing merges: each row is keyed by a hash of all its fields, so an overlapping export adds only rows not seen before. Nothing is uploaded.
- Coverage. The export has no range of its own. Pass the range you exported with --from/--to (a date, an ISO time, or the epoch milliseconds in the export URL's startDate/endDate); a bare --from/--to date is a whole local day, the same day reports bucket by. Without them the import covers the local days of its first and last event. Either way coverage ends no later than the CSV file's modification time, so usage after the export keeps its local estimate. Events outside --from/--to are refused. Coverage from several imports is merged.
- Replacement. Inside coverage, local cursor (IDE) and cursor-agent (CLI) calls are dropped at serve time and the imported events stand for them; outside it the local estimates stay. The export is the account's usage, which includes the Agent CLI. When the export holds Grok Bot events (grok-bot-*), the local grokbot mirror estimates are replaced the same way: Grok Bot bills the same account. The cached local calls are never touched, so --remove restores them.
- Rows. IDE events show under provider Cursor, project Cursor (imported); grok-bot-* events under provider Grok Bot, project Grok Bot (imported). Tokens: Input (w/o Cache Write) is input, Input (w/ Cache Write) cache write, Cache Read cache read, Output Tokens output. Model auto is cursor-auto (Cursor (auto), priced as Sonnet 4.5 like the local parser), cursor-grok-* drops its prefix, and grok-bot-* prices at the grok-4.6 rate like the local Grok Bot provider.

## Importing Cursor's own usage export (cont. 2)

- Cost. A dollar amount in Cost is kept as billed (costFromBilling, billing metered). Included and Free rows are priced from their tokens at API rates, the same API-equivalent value every local Cursor call gets, and carry billing subscription.
- Daily cache. An import or removal drops the Cursor, Cursor Agent and Grok Bot slices of the local days it covers and pulls the watermark back, so the next run re-derives those days.

## Automatic sync

src/cursor-sync.ts downloads the same export itself, so nobody has to click Export CSV: GET https://cursor.com/api/dashboard/export-usage-events-csv?startDate=<ms>&endDate=<ms>&strategy=tokens with the session cookie the quota adapter builds from the Cursor app's access token (src/quota/cursor.ts). The rows are byte-identical to a manual export, so they dedupe with manual imports by the same hash. Nothing is uploaded.

- When. report, today, month, overview and status --format menubar-json (the app's refresh) sync before they read, at most once an hour plus up to 5 minutes of random jitter, and for at most 45 seconds on an account's first month-long backfill and 15 seconds after that; a failure is silent and keeps the stored usage. A --provider filter that leaves out Cursor, Cursor Agent and Grok Bot skips the sync. mcp, doctor and audit stay offline and never sync. codeburn import cursor --sync syncs now and prints the import summary, ignoring the throttle, the backoff and the off switch.
- Window. An account's first sync reaches back to the earlier of the start of this month or 30 days ago, and happens once: every later one runs from the local day before the newest synced event to now, so a row Cursor posts late for the previous day is still picked up and older closed days are not downloaded again. Rows the server returns from before the window are ignored. A sync that finds nothing still leaves a (possibly empty) store and remembers the day, so a quiet account is not downloaded from scratch again; only a missing store starts over. Synced coverage ends at the newest event, so usage after it keeps its local estimate until the next sync.
