---
title: "Retrieving saved knowledge: Recover full content"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/recall.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Retrieving saved knowledge: Recover full content."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-recall.md
  - by-subject/agentmemory/docs/agentmemory-docs-recall-2.md
---

# Retrieving saved knowledge

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/recall.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Retrieving saved knowledge: Recover full content.

## Recover full content

Call memory_smart_search with a clipped result ID or an ID from
excluded_results. A query is not required for expansion:

```json
{
  "expandIds": "mem_example",
  "project": "my-project",
  "targetLayer": "memory"
}
```

Use a comma-separated string for MCP and an array of IDs for REST.
The response contains complete stored content for up to 20 accessible matching
records. The server examines at most 100 requested IDs per call and sets
truncated when a cap leaves requests unprocessed. Keep any agentId filter
from the original search.

The reduced local MCP fallback stores saved memories only. Memory-only recall
works there; observation-only recall returns no rows. It uses the same recall
budget response contract as the full server.

## Local regression evaluation

Run npm run build followed by npm run eval:recall. The evaluation creates a
fresh local iii instance, imports synthetic tool observations and saved memories,
and checks recall through REST and MCP without model calls or personal data.
Run npm run eval:handoff to check project and agent scope under load,
shared excerpts, restricted expansion and recall after restart.
See [evaluation setup](https://github.com/rohitg00/agentmemory/blob/v0.9.36/eval/README.md) for engine and sandbox requirements.
