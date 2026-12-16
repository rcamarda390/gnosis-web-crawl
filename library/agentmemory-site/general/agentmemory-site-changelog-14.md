---
title: "Changelog: Added"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Added."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-13.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-15.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Added.

## Added

- Installable Pi package and native OMP integration. Pi's @agentmemory/pi package contains the compiled extension and shared skills. Both connectors install project recall, capture, native memory tools and optional MCP, with bounded offline capture queues. The connector works before the separate Pi package's first npm publication.
- Native DSH capture ships inside AgentMemory, with prompt, tool and assistant-reply capture, privacy filtering and offline recovery. No separate capture package is needed (#1609, including instruction-file setup by hejiawow).
- Cursor workspace resolution maps lifecycle hooks to the correct project using validated paths and local session metadata, with detached stop/session-end delivery (#1112).
- Paged exports support collectionLimit, collectionOffset and collections through REST and MCP. Partial exports cannot be imported with strategy: "replace".
- Compression recovery preserves searchable captures after optional model compression fails. agentmemory compression inspects failures and supports scoped retries; summary repair resumes after late capture and restart.

## Fixed

- Saved-memory recall preserves project and agent scope, supports memory-only retrieval and retains recovery references when a token budget omits content. Graph retrieval uses bounded shared reads and keeps each observation's best score; optional reranking uses the model's actual paired-query scores.
- Vector recovery retains unfinished work across checkpoints, provider failures and restarts. Redis state mutations serialize per key within a worker, and deletion keeps graph and facet indexes consistent.
- Imports validate collection shapes and row keys before a replace operation deletes stored data. The import observation ceiling no longer changes with the ordinary capture limit.
- Hooks capture final assistant replies and distinguish separate subagent, task and notification events. Structured redaction preserves identifiers and retained custom-event content remains searchable.
- MCP keeps routine logs off stdout and reports when a write only reached its local fallback store. The viewer loads actions beyond the first page.
- JSONL import keeps real session times and no longer duplicates on re-import.parseJsonlText took startedAt/endedAt from the first and last line even when it was a timestampless metadata entry (last-prompt, cost-state), so the session got the import time. It now uses only entries that carry a timestamp. Observation ids are derived from the entry uuid (or session id and line position when absent) instead of a random id, so importing the same transcript again overwrites the same rows, and observationCount counts only rows that were new. Rows imported by earlier versions keep their random ids, so the first re-import after upgrading adds one last copy.
