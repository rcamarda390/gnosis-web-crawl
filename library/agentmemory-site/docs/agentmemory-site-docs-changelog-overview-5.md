---
title: "agentmemory changelog and release notes: Bug fixes"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/changelog/overview.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory changelog and release notes: Bug fixes."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-4.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-6.md
---

# agentmemory changelog and release notes

> Source: https://www.agent-memory.dev/docs/changelog/overview.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory changelog and release notes: Bug fixes.

## Bug fixes

* Superseded and wiped memories leave the search index, and flow-compressed and auto-paged memories are searchable.
* Compression no longer fails for good when the model leaves a raw & or < in its answer, as in 2>&1 or Vec<Row>.
* Scheduled reflection stops starting LLM calls when the next one would not fit its budget, and skips groups of memories that have not changed since the last run.
* Delete, evict, auto-forget, and retention paths hold the same lock as saves, so two writers no longer lose each other's changes.
* The offline hook spool keeps files it could not read. A 404 from the server during a restart no longer deletes the observation; it is retried.
* Replayed OpenCode capture events are stored once.
* A client that closes the stdio MCP server no longer writes an entry to mcp-crash.log.
* memory_save accepts concepts and files as arrays and forwards ttlDays and sourceObservationIds.
* Consolidation reinforces a fact that the model only reworded, instead of storing a copy.
* Function health follows the last 10 calls, so a fixed provider clears the warning.
* agentmemory connect works on native Windows. connect and status say when an agent is connected with MCP only and captures nothing on its own.
* pi recall injects the narrative of each result, and saved memories come before raw observations. See [pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-pi.md).
* Tool observations keep the subagent id and type that Claude Code hooks send.

November 9, 2026

Large stores keep working past 64 MiB, search returns every matching saved memory, and hook context reaches the model again.

## Upgrade notes

* New engine pin. agentmemory pins iii 0.25.1. The first start after the upgrade installs it. See [Upgrade](by-subject/agentmemory-site/docs/agentmemory-site-docs-upgrade.md).
* Large lists page. GET /agentmemory/memories and GET /agentmemory/relations without limit return 413 with a paging hint when the full list is too large. Use ?limit=N and nextCursor.
* Docker needs the provider name. The Compose files now forward AGENTMEMORY_LLM_PROVIDER. A provider key alone does not turn on LLM features. See [Docker](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-docker.md).

## New features

* Stores above 64 MiB keep working. Large reads page through the store instead of loading it in one piece.
* Session date filters. GET /agentmemory/sessions filters by startedAfter, startedBefore, endedAfter, and endedBefore.
* AGENTMEMORY_SUMMARY_TIMEOUT_MS sets the summary budget for large sessions on slow or local models.
* Orphaned facets. memory_diagnose and memory_heal find and remove facets whose target was deleted.

## Bug fixes

* Search no longer caps saved memories at three per query, and evicted memories leave the search indexes.
* Cursor subagent reports keep their type and reply. When a Cursor subagent finishes, agentmemory now records which subagent ran and its final summary. See [Cursor](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-cursor.md).
* Vector recovery finds older gaps. If an index was only partly embedded, startup now detects older records that still lack vectors and shows them as pending work. With AGENTMEMORY_VECTOR_BACKFILL=all, recovery covers the whole store instead of only recent records. See [Durability](by-subject/agentmemory-site/docs/agentmemory-site-docs-durability.md).
* PreToolUse context reaches the model, and enrichment is scoped to the current project.
* Captured text is redacted before it is cut to length, and compound secret key names are redacted.
* Placeholder keys such as sk-... count as unset. A success clears the circuit breaker, and content-filter rejections no longer open it.
* The stdio MCP server waits 190 seconds for proxied calls, so long consolidate and reflect calls finish.
* agentmemory connect honors CLAUDE_CONFIG_DIR.
* Fresh installs retry the engine download on network errors.

November 4, 2026

agentmemory now sends nothing to an outside AI provider until you choose one, and hooks never send data to a remote server over plain HTTP. Native Windows works without manual engine setup, startup no longer loses its search index to a slow state worker, and recall improves for scoped searches and for Chinese, Japanese, and Korean text.
