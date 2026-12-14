---
title: "Retrieving saved knowledge"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/recall.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Retrieving saved knowledge."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-recall-2.md
---

# Retrieving saved knowledge

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/recall.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Retrieving saved knowledge.

Use targetLayer: "memory" when you want records created by memory_save,
including their latest versions. Captured tool activity remains available through
targetLayer: "observation". Omitting the option, or passing "all", keeps mixed
search. Both memory_recall and memory_smart_search accept the option.

```json
{
  "query": "authentication deployment decision",
  "project": "my-project",
  "targetLayer": "memory",
  "format": "narrative",
  "token_budget": 900
}
```

Send these arguments to memory_recall, or POST them to
/agentmemory/search. The layer filter runs before keyword and vector candidate
limits and graph ranking, so a large observation history cannot consume the
saved-memory candidate slots. Search results include a layer field. Layer
selection does not change the default mixed ranking or delete captured activity.

memory_smart_search uses the same layer selection at /agentmemory/smart-search.
Its optional lesson list accompanies mixed search only. Use memory_lesson_recall
for lessons and memory_insight_list for insights. Layer selection is separate
from project and agentId; preserve scope filters when expanding results.

## Hand off a decision to a cloud worker or scheduled bot

Use [workspace tokens](by-subject/agentmemory/docs/agentmemory-docs-workspaces.md) to grant a worker access to a team’s
records or scheduled jobs. A team writer uses workspace_save, then the
reader calls workspace_search with the same team and project. Follow
a result’s sourceId with workspace_get. The workspace and personal
stores are separate.

The following example is for agents you trust with the same personal
daemon. The caller selects the project and agent filters. These filters
give a useful view of shared history but cannot enforce team permissions.

Use a stable project name across machines. A checkout path can change on every
job. Give each writer a distinct agentId. For example, a local coding agent
can send this to memory_save or POST it to /agentmemory/remember.

```json
{
  "content": "Quartz handoff requires a database snapshot before the maintenance window.",
  "project": "demo/atlas",
  "agentId": "developer"
}
```

A cloud worker can read the developer's decisions with agentId: "developer".
A scheduled bot that needs notes from every writer in this trusted project can
explicitly request a shared read through memory_recall or /agentmemory/search.

```json
{
  "query": "quartz handoff",
  "project": "demo/atlas",
  "agentId": "*",
  "targetLayer": "memory",
  "format": "narrative",
  "token_budget": 400
}
```

Read results for each source's obsId and optional agentId. Expand a clipped
note before relying on it. A bot should check live state before acting on an
old decision, including whether the work is already complete.

For a scheduled handoff on the full server, the writer can call
memory_signal_send with from, to, type: "handoff" and the saved ID as
content. On its next run, the recipient can call memory_signal_read with
its own agentId and unreadOnly: "true". Reading marks the signal read.
Use a durable task for work that needs retries. Validate the sender and expand
the ID under the recipient's configured project and allowed writer scope.
A signal alone grants no permission to act.

## Hand off a decision to a cloud worker or scheduled bot (cont. 1)

Point the standalone MCP client at the same server with AGENTMEMORY_URL and
supply AGENTMEMORY_SECRET through the host's secret manager. Set
AGENTMEMORY_FORCE_PROXY=1 if an unavailable server should fail the job
instead of letting it write to a local fallback. Use HTTPS for remote access.
Keep personal credentials out of clients with restricted access.

Keyword and vector searches now apply known agent IDs and explicit saved
memory projects before candidate limits. Older index entries without those
fields and session-derived projects still rely on stored-record checks after
ranking. Those checks also run for entries with known scope.
