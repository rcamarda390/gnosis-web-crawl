---
title: "Changelog: Added (cont. 3)"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Added (cont. 3)."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-18.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-20.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Added (cont. 3).

## Added (cont. 3)

- OpenCode 2 support in the OpenCode plugin (#1476, building on #1451 by Tyxiel). One agentmemory-capture.ts serves both plugin APIs: OpenCode 2 loads its setup() entry and OpenCode 1.x keeps the existing hooks. On OpenCode 2 it captures prompts, tool calls with their output, the assistant's answer, step and compaction events, injects memory on every model call, and requests a summary when a run finishes. Checked in live sessions on OpenCode 2.0.24, 1.18.34 and 1.17.10.

## Fixed

- Repeated identical prompts are kept (#1468). Hooks whose host sends no event id or time now include the hook timestamp in the id, so typing the same prompt twice stores it twice; retries still reuse the stored id.
- Cursor prompts are stored once (#1470). A per-session prompt ledger matches the session-end transcript back-fill against live captures, so a back-filled prompt is answered as a duplicate instead of stored a second time. Live prompts are never deduped by content.
- Concurrent spool writers cannot overwrite each other (#1468), and printed recovery commands (dead letter retry, spool drain, graph compact, the status page example) send the bearer token.
- Graph provenance is bounded. Each node and edge records only its own observation ids, capped at 32, which stops huge graph rows from crash-looping the worker during search (#1454, carries #1445 by david-waltermire).
- Search skips graph retrieval when AGENTMEMORY_GRAPH_WEIGHT=0 (#1446 by david-waltermire).
- A failed graph snapshot read no longer zeroes the snapshot; the delta is aborted instead (#1384 by cbsincool).
- The graph snapshot total can no longer be lower than the nodes it returns (#1385 by cbsincool).
- Ending an unknown session no longer creates a partial row that hung the sessions listing (#1252 by a652).
- Memories and vectors written just before agentmemory stop survive the restart (#1449).
- Forget and governance deletes count and audit only real deletions (#1449).
- Export refuses an oversized payload before assembling it and the REST endpoint returns 413; the MCP shim surfaces the refusal (#1449, #1422).
- Session and graph read-modify-write paths take locks, closing lost updates when several agents share one daemon (#1421).
- Hooks no longer exit before their observe request is sent on a slow start (#1456).
- A fresh vector index is checkpointed within 5 s and observations keep a bounded, sanitized copy of their source for replay and export (#1448).

## Fixed (cont. 1)

- Runtime config is re-seeded on every start, so --port, --instance and data-dir changes take effect after the first run (#1396, #1397).
- The "Memory elevated" alert no longer fires on a healthy process (#1409).
- The viewer stops blinking and keeps data on a failed refresh, and dashboard numbers match the API (#1407).
- Consolidation and provider detection use the same check, and functions that need an LLM show as off instead of failed (#1433).
- Worker shutdown no longer hangs when the engine is already gone (#1396).
- Fresh installs are portable and persistent, and native and Docker removal stops the worker before the engine (#892).
- OPENAI_EMBEDDING_API_KEY is honored when the embedding provider is auto-detected or chosen, and wins over OPENAI_API_KEY; blank keys count as unset (#1472).
- SessionStart context reaches hosts that expect structured hook output. When the hook input names the SessionStart event, context is returned as hookSpecificOutput.additionalContext; hosts that send no event name still get plain text (#1472).
