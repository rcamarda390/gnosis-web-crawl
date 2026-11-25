---
title: "Cursor"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/cursor.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Cursor."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-cursor-2.md
---

# Cursor

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/cursor.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Cursor.

Cursor IDE chat history.

- Source: src/providers/cursor.ts
- Loading: lazy (src/providers/index.ts:44-57). The node:sqlite import is the heavy dependency that justifies lazy loading.
- Test: tests/providers/cursor.test.ts (77 lines), tests/providers/cursor-bubble-dedup.test.ts (176 lines)

## Where it reads from

A single SQLite database per platform:

| Platform | Path |
|---|---|
| macOS | ~/Library/Application Support/Cursor/User/globalStorage/state.vscdb |
| Windows | %APPDATA%/Cursor/User/globalStorage/state.vscdb |
| Linux | $XDG_CONFIG_HOME/Cursor/User/globalStorage/state.vscdb, falling back to ~/.config/Cursor/User/globalStorage/state.vscdb |

Windows honors APPDATA, falling back to AppData/Roaming under the home directory when it is unset or empty. Workspace mappings come from the database's sibling workspaceStorage folder, so they follow the same redirected root. Explicit database overrides take precedence. Changes to APPDATA or XDG_CONFIG_HOME invalidate Cursor's session-cache fingerprint.

The result cache also checks the resolved database path, so a different data root cannot reuse the previous database's calls just because its size and modification time match. The daily-cache migration backfills historical usage found under corrected editor roots.

## Storage format

SQLite. Two parallel sources within the same db:

1. Bubbles (cursor.ts:201-331): per-message rows. The richer source.
2. agentKv (cursor.ts:350-460): per-conversation key-value blobs. The fallback for older sessions.

The parser tries both and dedupes via seenKeys.

## Caching

src/cursor-cache.ts writes ~/.cache/codeburn/cursor-results.v<n>.json (override with $CODEBURN_CACHE_DIR). The unsuffixed cursor-results.json is left for older binaries; a matching-version copy is adopted once and never overwritten. Cache identity includes the resolved database path and the combined modification time and size of state.vscdb and its WAL, when present. Atomic write via temp + rename.

## Deduplication

- Bubbles: per bubbleId (cursor.ts:282).
- agentKv: per requestId (cursor.ts:429).

## Quirks

- 180-day lookback. The bubbles query bounds itself to the trailing 180 days (cursor.ts:205). Older history is ignored. If a user reports "Cursor data missing", confirm the date range first.
- 250 000 bubble cap. Power users with massive history are capped to prevent unbounded memory. If you need to raise this, also raise the cache size budget.
- Per-conversation user-message queue. The parser caches the user-message stream per conversation to avoid an O(n) shift on every turn (cursor.ts:171-191).
- agentKv has no per-message timestamp. The DB file's mtime is used as the timestamp for every agentKv-derived call (cursor.ts:358-363). This is wrong but consistent.
- Cursor v3 reports zero token counts. The parser falls back to char-counting (CHARS_PER_TOKEN = 4) for those rows (cursor.ts:265-272).

## Importing Cursor's own usage export

The local database carries no per-turn token counts and none of the cache reads Cursor re-sends on every request, so local figures are estimates and run far below Cursor's dashboard. When a period still holds local Cursor or Cursor Agent dollars that no import covers, codeburn overview says so in one dim line under the bottom line (includes $X of Cursor priced from local files, not Cursor's bill) instead of letting the estimate read as the bill (#1545). Cursor's dashboard exports every usage event with the token split it billed:

```
codeburn import cursor ~/Downloads/usage-events-2026-09-25.csv --from 2026-08-27 --to 2026-09-25
codeburn import cursor --remove
```
