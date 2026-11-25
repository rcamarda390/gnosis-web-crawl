---
title: "Data Locations"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/data-locations
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Data Locations."
relates_to:
---

# Data Locations

> Source: https://codeburn.app/docs/data-locations · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Data Locations.

Where each provider stores session data on disk and how CodeBurn reads it.

## Claude Code

JSONL at ~/.claude/projects/<sanitized-path>/<session-id>.jsonl. Each assistant entry contains model name, token usage (input, output, cache read, cache write), tool\_use blocks, and timestamps.

## Codex

JSONL at ~/.codex/sessions/YYYY/MM/DD/rollout-*.jsonl with token_count events containing per-call and cumulative token usage, and function_call entries for tool tracking.

## Cursor

SQLite database:

- macOS: ~/Library/Application Support/Cursor/User/globalStorage/state.vscdb
- Linux: ~/.config/Cursor/User/globalStorage/state.vscdb
- Windows: %APPDATA%/Cursor/User/globalStorage/state.vscdb

Token counts are in cursorDiskKV table entries with bubbleId: key prefix. Parsed results are cached at ~/.cache/codeburn/cursor-results.json.

## OpenCode

SQLite databases at ~/.local/share/opencode/opencode*.db. CodeBurn queries the session, message, and part tables read-only. Subtask sessions are excluded to avoid double counting. Respects XDG_DATA_HOME.

## Gemini CLI

Single JSON files at ~/.gemini/tmp/<project>/chats/session-*.json. Each session embeds real token counts per message.

## DeepSeek Harness

Logs at ~/.dsh/sessions (DSH_HOME relocates the root), either zstd-compressed or as a plain session.jsonl. One call per turn step, priced from the shared tables because DSH records tokens but no cost. The compressed form needs Node 22.15 or newer for zlib zstd support; below that DSH is skipped with a notice rather than counted as $0.

## Pi / OMP

JSONL at ~/.pi/agent/sessions/<sanitized-cwd>/*.jsonl (Pi) and ~/.omp/agent/sessions/<sanitized-cwd>/*.jsonl (OMP). Token usage comes from inline toolCall content blocks.

## OpenClaw

JSONL at ~/.openclaw/agents/*.jsonl. Also checks legacy paths .clawdbot, .moltbot, .moldbot.

## KiloCode

ui_messages.json from each task directory in VS Code's globalStorage, filtering type: "say" entries with say: "api_req_started".

## Amp

One JSON file per thread under ~/.local/share/amp/threads/, or under $AMP_DATA_DIR/threads/ when Amp's own override is set.

## Command Code

JSONL at ~/.commandcode/projects/<project-slug>/<session-id>.jsonl. Sidecar files next to each session are skipped. CODEBURN_COMMANDCODE_DIR replaces ~/.commandcode.

## Deduplication

CodeBurn deduplicates messages across providers using provider-specific keys: API message ID for Claude, cumulative token cross-check for Codex, conversation/timestamp for Cursor, session ID for Gemini, session+message ID for OpenCode, and responseId for Pi/OMP.

## Cache Layers

| File | Invalidation |
| --- | --- |
| codex-results.json | mtime + size per Codex JSONL |
| cursor-results.json | mtime + size of Cursor SQLite db |
| daily-cache.json | Tracks lastComputedDate; new days backfilled |

All caches live at ~/.cache/codeburn/ (override with CODEBURN_CACHE_DIR), use atomic writes, and carry a version field that forces recompute when bumped.
