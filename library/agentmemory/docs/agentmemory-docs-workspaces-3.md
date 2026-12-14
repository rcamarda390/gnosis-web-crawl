---
title: "Private and team workspaces: Save and recall (cont. 1)"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/workspaces.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Private and team workspaces: Save and recall (cont. 1)."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-workspaces.md
  - by-subject/agentmemory/docs/agentmemory-docs-workspaces-2.md
  - by-subject/agentmemory/docs/agentmemory-docs-workspaces-4.md
---

# Private and team workspaces

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/workspaces.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Private and team workspaces: Save and recall (cont. 1).

## Save and recall (cont. 1)

| Operation | Team permission | Request and response |
| --- | --- | --- |
| save | write | Supply up to 512 messages with role, content and optional millisecond timestamp. The request limit is 1 MiB. A successful write returns HTTP 201 and an ID. A retry returns 200 with the same ID. A change to the filtered payload for the same actor, project, team and event returns 409. Omitting eventId creates a new ID each time. |
| search | read | Supply a query. Limit defaults to 10 and accepts 1 through 100. Set expand to false to search only direct passages. |
| get | read | Supply a result's sourceId as id to recover its complete batch under the same scope. |
| forget | forget | Supply id. The operation removes content from the live store and invalidates recall. A content-free tombstone prevents delayed replay and returns 410 on retry. Manage old backups separately. |
| export | export | Return the live records for this project in this private or shared scope. Intended for projects that fit in one transport frame. |

Search returns verbatim slices of the stored, privacy-scrubbed text. The message number and UTF-16 offsets are zero-based with an exclusive end. The author is authenticated. Roles and event dates are supplied by writers. Missing dates stay absent. The same session can contain multiple disjoint matches. A result with via names an earlier passage that led to it through a neighboring message or a matching name or identifier. These are leads to verify. A name match establishes neither causality nor which decision is current.

## Follow an answer back to the source

When a result leaves a question open, request the surrounding passages. Pass its sourceId as id and copy message and start from the result. The example values below assume the match was at the beginning of the second message.

```json
{
  "op": "get",
  "team": "atlas",
  "project": "release",
  "id": "REPLACE_WITH_SOURCE_ID",
  "window": { "message": 1, "start": 0, "before": 2, "after": 3 }
}
```

The response contains window.anchor, window.passages, window.hasBefore and window.hasAfter. The window stays in the anchor's session. It can cross saved batches. Batches follow server creation time, then ID, then message and slice order. Each side defaults to two passages and accepts 0 through 10. Use the first or last returned passage as the next anchor. A missing slice returns 404. Omit window for the original batch.

An agent can then search a second time for a name or identifier it found. Set session to restrict the search to that session, or omit it to look across this project. Set from and until to select message timestamps in Unix milliseconds. The lower bound is inclusive and the upper bound is exclusive. Undated passages are skipped when a bound is present. Pass up to 100 passage IDs in exclude to avoid repeating earlier results. The filters apply before the limit, including to linked neighbors and semantic matches. Every follow-up checks the current grants. Set a call and context budget in the caller.

## Search across conversations

Set "groupBy": "session" when the question spans several conversations. For example, send {"op":"search","team":"atlas","project":"release","query":"billing dates","groupBy":"session","limit":5} to get up to five different sessions. The default search can return several passages from one session.

With grouping, lexical search combines two rankings using reciprocal rank fusion with a constant of 60. One ranks each session by its strongest matching passage. The other searches all eligible text in each session together. Both honor time and exclusion filters. The result still points to a single passage you can inspect with a window. Follow up with session and omit groupBy to find more evidence in that conversation.

Hybrid search uses the grouped lexical order for its ranking bonus and keeps the best final passage per session before applying the limit. In a large project the candidate pool is then up to 100 separate sessions. Grouping builds a second text index on demand. Filtered searches rebuild it for the selected passages.
