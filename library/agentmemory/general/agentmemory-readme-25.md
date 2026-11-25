---
title: "agentmemory README: Environment Variables (cont. 3)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: Environment Variables (cont. 3)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-24.md
  - by-subject/agentmemory/general/agentmemory-readme-26.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: Environment Variables (cont. 3).

## Environment Variables (cont. 3)

| Method | Path | Description |
|--------|------|-------------|
| GET | /agentmemory/health | Health check (always public) |
| GET | /agentmemory/status | What is wrong and how to fix it (HTML for browsers, JSON otherwise) |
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
| POST | /agentmemory/forget | Delete observations |
| POST | /agentmemory/enrich | File context + memories + bugs |
| GET | /agentmemory/profile | Project profile |
| GET | /agentmemory/export | Export all data |
| POST | /agentmemory/import | Import from JSON |
| POST | /agentmemory/graph/query | Knowledge graph query |
| POST | /agentmemory/graph/reset | Start an empty graph generation; retain observations and memories |
| POST | /agentmemory/graph/compact | Trim oversized graph provenance |
| POST | /agentmemory/team/share | Share with team |
| GET | /agentmemory/audit | Audit trail |

Full endpoint list: [generated REST reference](https://github.com/rohitg00/agentmemory/blob/HEAD/plugin/skills/agentmemory-rest-api/REFERENCE.md)

</details>

## Environment Variables (cont. 4)

Capture delivery. Hooks send each observation once to POST /agentmemory/observe with an eventId. It is the host's own id for the call when the payload has one (for example Claude Code's tool_use_id), otherwise a hash of the session, hook type, tool name, input, output and host timestamp. The server writes the event to a capture inbox in the state store, stores the observation, then removes the inbox entry. The status code says what happened:

| Status | status field | Meaning |
|---|---|---|
| 201 | accepted | Stored. observationId is the new observation. |
| 202 | accepted (state: "retrying") | Accepted, but storing failed. The server retries it, also after a restart. |
| 200 | duplicate | This eventId was already accepted. observationId is the existing observation; nothing new is stored. |
| 400 / 422 | rejected | Invalid payload, or storing failed for good (the event is kept as a dead letter). |
| 503 | rejected (retryable: true) | The inbox is full (AGENTMEMORY_CAPTURE_INBOX_MAX). Hooks spool the event and send it later. |
