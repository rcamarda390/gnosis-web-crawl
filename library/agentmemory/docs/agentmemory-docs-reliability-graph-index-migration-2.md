---
title: "Bounded graph indexes and legacy migration: Bounded graph indexes and legacy migration (continued 2)"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/reliability/graph-index-migration.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Bounded graph indexes and legacy migration: Bounded graph indexes and legacy migration (continued 2)."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-reliability-graph-index-migration.md
  - by-subject/agentmemory/docs/agentmemory-docs-reliability-graph-index-migration-3.md
---

# Bounded graph indexes and legacy migration

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/reliability/graph-index-migration.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Bounded graph indexes and legacy migration: Bounded graph indexes and legacy migration (continued 2).

## Bounded graph indexes and legacy migration (continued 2)

A sealed build with a missing control cannot resume; it requires a new explicit migration so orphaned journals are never reused. A corrupt derived index control can be replaced by a new explicit migrate --allow-legacy-scan build. Storage failures do not authorize replacement. Missing or corrupt manifest pages stop the build before publication. Restore the saved manifest before resuming. A paused index caused by an unsupported canonical ID requires repairing the source record and starting migrate --allow-legacy-scan again. Graph reset or replacement supersedes an older migration; its late writes stay in the old generation. Reset deliberately clears the logical graph and is not a migration shortcut.

Progress and recovery journals use the configured state backend. An acknowledged state write is not a filesystem flush guarantee: the engine's persistence window still applies. Crash recovery tests wait for the sealed manifest to reach disk before terminating the worker and engine. They do not establish power-loss atomicity across separate state scopes.

Oversized source fields remain in canonical storage. Bounded projections record partial coverage when they cannot represent a field fully, and status exposes the affected record count. A ready index with partial coverage does not claim every graph fact is searchable. Search budgets and pagination can also truncate a request; callers should check its graph diagnostics.

## Bounded graph indexes and legacy migration (continued 3)

Indexes add storage and write overhead. A replacement build isolates previous derived records by build ID. Before it discovers or indexes anything, it removes the build it replaces one record at a time: it walks the old build's node, edge and history inventory lists and deletes each record with its posting entries. Records that no inventory list reaches, such as stale nodes, are deleted later: while the build indexes each manifest ID, it also deletes that ID's old record if one is left. The walk never lists an index data scope, so each request stays far below the engine frame limit, and the old data shrinks before the migration indexes any record. Graph writes made while it runs are still indexed into the new build at once, so the new build can grow a little during the removal. A 0.9.34 or earlier index (schema 2 or 3) also kept empty posting roots that no record points to any more, and an explicit migration may replace a build whose half-done write could not be finished. For those builds, after the walk, the removal lists the keys of each of that build's data scopes once and deletes the old build's leftovers. At that point the scopes hold only those leftovers and the few keys that live graph writes have already added to the new build. If a listing fails, for example because it exceeds the frame limit, the leftovers in that scope stay, and graph-index status says how many scopes it could not list. The removal saves its progress with the job and resumes after a restart. Old graph generations are not removed. Bounded records and reads do not imply bounded total storage.
