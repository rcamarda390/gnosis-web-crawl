---
title: "agentmemory README: Multi-agent memory (AGENT_ID + AGENTMEMORY_AGENT_SCOPE)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Multi-agent memory (AGENT_ID + AGENTMEMORY_AGENT_SCOPE)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-27.md
  - by-subject/agentmemory/general/agentmemory-readme-29.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Multi-agent memory (AGENT_ID + AGENTMEMORY_AGENT_SCOPE).

## Multi-agent memory (AGENT_ID + AGENTMEMORY_AGENT_SCOPE)

In multi-agent setups where several roles share one agentmemory server (architect / developer / reviewer / researcher / support-agent), AGENT_ID tags every write with the role that made it. AGENTMEMORY_AGENT_SCOPE controls whether recall filters by that tag.

```env
TEAM_ID=company
USER_ID=engineering-team
AGENT_ID=architect
AGENTMEMORY_AGENT_SCOPE=isolated  # optional; default "shared"
```

Two modes:

| Mode | Tag writes | Filter recall | When to use |
|------|------------|---------------|-------------|
| shared (default) | yes | no | Cross-agent context with audit trail. Architect can see what developer noted, but every row records who said it. |
| isolated | yes | yes | Default to the configured agent’s records. Explicit request filters can override this default. |

What gets tagged when AGENT_ID is set: Session.agentId, RawObservation.agentId, CompressedObservation.agentId, Memory.agentId. The role flows from api::session::start → mem::observe → mem::compress → KV.

GET /agentmemory/sessions also filters by time with startedAfter, startedBefore, endedAfter and endedBefore (ISO 8601, for example 2026-10-09 or 2026-10-09T12:00:00Z; a value without a zone is read as UTC, and a + in an offset must be URL-encoded as %2B; after is inclusive, before is exclusive). Sessions with no value for the filtered field are excluded, and an invalid timestamp returns 400.

Pass agentId in the JSON body for /agentmemory/search and /agentmemory/smart-search, or as a query parameter on the sessions, memories and observations lists. A caller can select another agent or use * to read across agents. On /memories, includeOrphans=true includes older untagged records. Use workspace credentials when clients need different permissions.

## Multi-agent memory (AGENT_ID + AGENTMEMORY_AGENT_SCOPE) (cont. 1)

Per-call override: POST /agentmemory/session/start and POST /agentmemory/remember accept an agentId in the request body that takes precedence over AGENT_ID. This is useful for runtimes routing many roles through one server process. The MCP memory_save tool exposes the same agentId field, the standalone stdio server forwards both agentId and project, and saved memories carry agentId into the search index, so agent-scoped search covers memories as well as observations.

In shared mode, a call without an explicit agent or default AGENT_ID can use unscoped records. In isolated mode, search requires an explicit agent filter or a configured default.

## Ports

The API and viewer bind to loopback by default.

| Port | Purpose | Env override |
|---|---|---|
| 3111 | REST API, MCP HTTP and live viewer events | III_REST_PORT |
| 3113 | Viewer UI | III_VIEWER_PORT |

--port <N> sets the REST port and defaults the viewer to N+2. Use --instance N for a separate runtime. Internal runtime listeners must remain private; see the [deployment guide](https://github.com/rohitg00/agentmemory/blob/v0.9.36/deploy/README.md) before exposing the service remotely.

## Storage backend: file (default) vs Redis

The default file store needs no separate database service. Redis is optional with AGENTMEMORY_STATE_BACKEND=redis and AGENTMEMORY_REDIS_URL. Changing backends does not copy existing memories. Follow the [storage and backup guide](by-subject/agentmemory/docs/agentmemory-docs-reliability-state-storage.md) for persistence settings, Redis limitations and authenticated export/import.
