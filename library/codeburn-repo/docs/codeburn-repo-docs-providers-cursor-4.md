---
title: "Cursor: Exact or estimated"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/cursor.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Cursor: Exact or estimated."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-cursor.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-cursor-3.md
---

# Cursor

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/cursor.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Cursor: Exact or estimated.

## Exact or estimated

- Exact (billed sync). Inside synced or imported coverage, calls and tokens are Cursor's own billed events: one row per request, with the cache reads the local database never records. Rows with a dollar amount ($1.25) show that amount as is (costFromBilling). Plan rows say Included, Free or - instead, so CodeBurn prices their exact tokens at list rates and tags them subscription. auto and grok-bot-* rows never name the model that served them, so their list price is a stand-in and they stay costIsEstimated. Named models (claude-opus-5-thinking-high, composer-2.5, cursor-grok-4.6-high) are not.
- Estimated (local). Everything outside coverage is read from state.vscdb and is costIsEstimated: no bubble carries a real tokenCount (it stays {0,0}), and composerData.usageData is an empty object, so output is reply text / 4 and input is the context meter or prompt text / 4. On a real account over 30 days this ran far below the bill on tokens (no cache reads at all) and above it on calls (one bubble is not one request). Local estimates remain before the first sync's window, and after the newest synced event until the next sync, so today can mix both.
- How to get exact. Stay signed in to Cursor with the sync on (default), or run codeburn import cursor --sync. Older history: export the CSV at cursor.com/dashboard/usage and codeburn import cursor <file.csv> --from ... --to ....

## When fixing a bug here

1. Always reproduce against a fixture, not a real db. SQLite over the live db is racy; the user might be using Cursor while you read.
2. If the bug is "tokens are zero", check whether the row is a v3 zero-token bubble, in which case the char-fallback should kick in.
3. If the bug is "duplicate counts", check both bubbleId dedup and the cross-provider seenKeys dedup.
4. Cache poisoning is the most common failure mode after a Cursor schema change. Bump CURSOR_CACHE_VERSION in src/cursor-cache.ts so old caches are invalidated.
