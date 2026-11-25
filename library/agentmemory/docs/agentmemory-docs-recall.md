---
title: "Retrieving saved knowledge"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/recall.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use Retrieving saved knowledge."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-recall-2.md
---

# Retrieving saved knowledge

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/recall.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use Retrieving saved knowledge.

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

## Original memory types

Saved memories have their own type, such as fact, preference, or
architecture. Search adapts them to the observation format, where type
remains decision. Read memoryType for the original saved-memory type.

Compact search returns memoryType beside type. Expanded search and full
recall put it inside observation. Compact and narrative recall retain it,
including shortened previews. Ordinary observations and lessons omit it.

For example, a saved fact appears as:

```json
{
  "type": "decision",
  "memoryType": "fact"
}
```

Older persisted indexes need no migration: compact smart search resolves the
type from the authorized saved record. Stored memory types and the observation
type enum do not change. The reduced local MCP fallback adds memoryType while
retaining its existing compact response fields.

## Budgeted recall

All three memory_recall formats (full, compact, narrative) return structured
JSON through both REST and MCP. Narrative output includes its readable text
field alongside results and budget metadata. Clients that previously consumed
raw narrative MCP text should parse the JSON and read text.

- matched_count counts scoped, ranked matches within the requested limit.
  It is not a corpus-wide count.
- content_truncated: true on a result marks a shortened preview. Its ID remains
  intact. Full previews can omit facts, concepts, files, and optional fields to
  fit the budget; available agent identity, confidence, and origin channel/time
  are retained. The stored record remains unchanged.
- excluded_by_budget counts matched records that were not returned.
- excluded_results contains up to ten recovery references with IDs, session
  IDs, and short titles. excluded_results_truncated indicates more omissions.
- minimum_budget appears when the budget cannot fit even the top result's
  smallest identity-bearing preview. Increase the budget or expand the reference.
- truncated covers either shortened content or omitted results.

The highest-ranked match is kept first, with a preview when necessary. Packing
preserves rank order; it does not replace a long top match with smaller,
lower-ranked records. matched_count: 0 means no selected matches. Empty results
with a positive matched_count mean the budget prevented a preview.

tokens_used is a heuristic: the sum of each returned result's serialized JSON
length divided by three, rounded up. token_budget caps that estimate. It is not
an exact model-token count or a cap on the whole response. The JSON envelope,
recovery metadata, and narrative text copy add overhead outside that estimate.
Use compact recall followed by selective expansion when response size matters.
