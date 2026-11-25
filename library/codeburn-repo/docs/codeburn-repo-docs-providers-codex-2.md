---
title: "Codex: Deduplication"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/codex.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Codex: Deduplication."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-codex.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-codex-3.md
---

# Codex

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/codex.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Codex: Deduplication.

## Deduplication

Forked rollouts copy the parent's history before their own work. Replays with
the parent's original timestamps remain replay records until timestamps reach
the fork's session_meta; re-timestamped history is treated as a burst while
each event is within one second of the previous replay event. The first larger
gap ends the burst, so a real first turn 3.5-4.8 seconds after the fork is not
discarded by a fixed five-second window. Replayed cumulative snapshots still
advance the parser's delta baseline without producing calls, and the shared
parent key continues to deduplicate exact replays after the burst. The boundary
state is stored with the incremental Codex resume checkpoint.

Four layers, in order:

1. Usage-source handover: newer rollouts emit a top-level token_usage_record before the matching token_count. Count legacy token_count events until the first record with recognized numeric usage counters, then use response records alone and suppress later twins/re-emissions. An empty or malformed record does not switch sources. This captures work that a compacted or interrupted turn's token_count can omit.
2. Byte-identity collapse (#257): before that handover, a token_count event whose info payload is byte-identical to the previous event's is a re-emission of the same event, not a new request, and is skipped regardless of cumulative presence. Measured on public rollouts (53 sessions / 1313 events): 603 are such repeats.
3. Equal-cumulative guard: with total_token_usage.total_tokens present, an event whose cumulative total equals the predecessor's is skipped.
4. seenKeys cross-session key: response records use their response_id under the fork-parent/session namespace, so replayed records collide with the parent. A record without an id uses its physical path and line offset. Legacy cumulative events use codex:<forkedFromId|sessionId>:<total>:<input>:<cached>:<output>:<reasoning>; without cumulative identity they use codex:record:<path>:<line offset>.

## Deduplication (cont. 1)

Estimated events that fall back to char-counting use codex:<sessionId>:<timestamp>:est<n>.

## Native tool attribution

web_search_call, tool_search_call, and image_generation_call are recorded
as WebSearch, ToolSearch, and ImageGeneration. event_msg/item_completed
records whose item type is WebSearch share the same WebSearch identity.
Persisted WebSearch extension items also appear with type: "Extension" and
kind: "web.search"; only that explicit kind maps to WebSearch.
Repeated status updates and mirrored records collapse by their stable item id
(or call_id for tool search); records without one remain distinct because
query or result text is not a safe identity. The exception is the id-less
web_search_call that Codex builds of May 2026 write right after each
item_completed WebSearch: it repeats that item's action and is not counted
again.

The first observed status records activity, whether partial or completed. Native
items add tool attribution only: they do not change token usage,
webSearchRequests, or cost. Fork replay suppression compares native item IDs
against the readable parent's native identities, so a new item can count before
the usage replay anchor while an exact parent item stays suppressed. Items
without IDs or without a readable parent retain burst suppression. When a
native tool item arrives
after the final usage record in its task, it is attached to that task's last
call. Large image results and search result arrays stay out of the compact
decoded entry; the decoder scans direct id/type/kind fields and copies only
bounded field windows.
