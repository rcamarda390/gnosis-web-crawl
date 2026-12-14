---
title: "Retrieving saved knowledge: Original memory types"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/recall.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Retrieving saved knowledge: Original memory types."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-recall.md
  - by-subject/agentmemory/docs/agentmemory-docs-recall-3.md
---

# Retrieving saved knowledge

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/recall.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Retrieving saved knowledge: Original memory types.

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

With a query and a budget, narrative recall gives higher-ranked notes more
room. When at least 360 estimated tokens remain, it reserves up to half for
the next note. A short next note needs only its actual cost. For example,
a budget of 1,200 typically gives three long notes 600, 300 and 300 tokens.
A clipped narrative is a verbatim passage near matching query terms. It can
start in the middle of the source and falls back to the beginning when no
terms match. Selecting a passage requires no model calls.

In transcripts and logs, repeated labels such as Builder: can dominate a
search for that writer's decision. When a query word appears as a repeated
line label, the preview gives more weight to less frequent matching words in
that record. This affects only the choice of passage. Record order, scope
and stored content stay the same.

## Budgeted recall (cont. 1)

The highest-ranked match is kept first, with a preview when necessary. Packing
preserves rank order; it does not replace a long top match with smaller,
lower-ranked records. matched_count: 0 means no selected matches. Empty results
with a positive matched_count mean the budget prevented a preview.

tokens_used is a heuristic: the sum of each returned result's serialized JSON
length divided by three, rounded up. token_budget caps that estimate. It is not
an exact model-token count or a cap on the whole response. The JSON envelope,
recovery metadata, and narrative text copy add overhead outside that estimate.
Use compact recall followed by selective expansion when response size matters.
