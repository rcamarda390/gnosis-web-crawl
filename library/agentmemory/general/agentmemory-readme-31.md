---
title: "agentmemory README: Environment Variables (cont. 3)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Environment Variables (cont. 3)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-30.md
  - by-subject/agentmemory/general/agentmemory-readme-32.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Environment Variables (cont. 3).

## Environment Variables (cont. 3)

| Method | Path | Description |
|--------|------|-------------|
| GET | /agentmemory/livez | Public liveness probe (does not check storage or providers) |
| GET | /agentmemory/health | Authenticated health status and function metrics |
| GET | /agentmemory/status | Authenticated diagnostics and fixes (HTML for browsers, JSON otherwise) |
| GET | /agentmemory/viewer/snapshot | Everything the viewer shows, in one response |
| POST | /agentmemory/session/start | Start session + get context |
| POST | /agentmemory/session/end | End session; final: false (per-turn hooks) defers completion until the session is idle |
| POST | /agentmemory/observe | Capture observation (see capture delivery below) |
| GET | /agentmemory/capture | Capture inbox, dead letters and offline spool |
| POST | /agentmemory/capture/retry | Retry dead-letter captures |
| POST | /agentmemory/capture/drain | Send the local offline spool now |
| POST | /agentmemory/smart-search | Hybrid search |
| POST | /agentmemory/context | Generate context |
| POST | /agentmemory/remember | Save to long-term memory |
| POST | /agentmemory/search | Search saved memories and captured activity within a token budget |
| POST | /agentmemory/workspace | Private or team memory and jobs with a workspace bearer token |
| POST | /agentmemory/workspace/mcp | Workspace MCP using the same token and grants |
| POST | /agentmemory/forget | Delete observations |
| POST | /agentmemory/enrich | File context + memories + bugs |
| GET | /agentmemory/profile | Project profile |
| GET | /agentmemory/export | Export selected personal collections with paging for large stores |
| POST | /agentmemory/import | Import from JSON |
| POST | /agentmemory/graph/query | Knowledge graph query |
| POST | /agentmemory/graph/reset | Start an empty graph generation; retain observations and memories |
| POST | /agentmemory/graph/compact | Trim oversized graph provenance |
| POST | /agentmemory/team/share | Share with team |

## Environment Variables (cont. 4)

| Method | Path | Description |
|--------|------|-------------|
| GET | /agentmemory/audit | Audit trail |

See the [generated REST reference](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/agentmemory-rest-api/REFERENCE.md) for all endpoints, [budgeted recall](by-subject/agentmemory/docs/agentmemory-docs-recall.md) for search filters and [storage and backup](by-subject/agentmemory/docs/agentmemory-docs-reliability-state-storage.md) for paged exports.

</details>

Capture delivery. Hooks send each observation once to POST /agentmemory/observe with an eventId. It is the host's own id for the call when the payload has one (for example Claude Code's tool_use_id), otherwise a hash of the session, hook type, tool name, input, output and host timestamp. The server writes the event to a capture inbox in the state store, stores the observation, then removes the inbox entry. The status code says what happened:

| Status | status field | Meaning |
|---|---|---|
| 201 | accepted | Stored. observationId is the new observation. |
| 202 | accepted (state: "retrying") | Accepted, but storing failed. The server retries it, also after a restart. |
| 200 | duplicate | This eventId was already accepted. observationId is the existing observation; nothing new is stored. |
| 400 / 422 | rejected | Invalid payload, or storing failed for good (the event is kept as a dead letter). |
| 503 | rejected (retryable: true) | The inbox is full (AGENTMEMORY_CAPTURE_INBOX_MAX). Hooks spool the event and send it later. |
