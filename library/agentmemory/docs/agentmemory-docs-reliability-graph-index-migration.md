---
title: "Bounded graph indexes and legacy migration"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/reliability/graph-index-migration.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Bounded graph indexes and legacy migration."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-reliability-graph-index-migration-2.md
---

# Bounded graph indexes and legacy migration

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/reliability/graph-index-migration.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Bounded graph indexes and legacy migration.

Graph retrieval uses generation-scoped indexes maintained with canonical graph writes. Graph search and graph-index status do not list legacy node, edge or history scopes. Startup lists them only to rebuild an index in an older layout; see Index size and memory use. Any uninitialized store without an index, including a fresh installation, reports needs-migration; keyword search, vector search and capture remain available. Missing metadata cannot prove a store is empty without a scan, so the initialization command below is explicit for both fresh and existing stores.

Inspect the selected server without starting it or modifying graph data:

```sh
agentmemory graph-index status --json
```

To build indexes for existing graph data, schedule a maintenance window and explicitly authorize discovery:

```sh
agentmemory graph-index migrate --allow-legacy-scan --json
```

Initial discovery is not bounded. The pinned engine cannot paginate its state listings. Migration reads each complete legacy node, edge and history scope once, including full record values. Large stores can consume substantial memory and delay other requests during those reads. An HTTP timeout does not cancel an engine allocation already in progress. No ordinary search or status request authorizes this scan. Startup runs it in one case: when an index that was already built uses an older layout, startup rebuilds it in the current layout, and that rebuild discovers the graph IDs this way. If that discovery is interrupted, the next start runs it again from the beginning.

The command returns a job ID after saving its intent. It runs in the background in an isolated index build within the current graph generation; canonical records are preserved. Capture, imports, mesh updates, temporal changes and snapshot restores maintain that build while migration runs. Status reports discovered and processed totals, readiness and partial coverage.

## Bounded graph indexes and legacy migration (continued 1)

Discovery writes an ID manifest with at most 128 entries and 32 KiB per page, then seals it. The build rereads each current canonical record under the graph writer lock before updating its index, and saves progress after the index write. Replaying an interrupted cursor is idempotent. Writes made after discovery are also indexed, and records removed during migration are not resurrected.

After a restart, a sealed manifest resumes without listing a legacy scope or reading the old snapshot. Startup also finishes an index write that a restart interrupted on a ready index, so graph retrieval does not wait for the next graph write. If a pending legacy graph transaction needs snapshot recovery, the job pauses until you run an explicit resume. If that transaction has no recoverable journal, start a new migrate --allow-legacy-scan build. To resume immediately:

```sh
agentmemory graph-index resume --json
```

If discovery did not finish, startup does not resume it, unless the job is the automatic layout upgrade described under Index size and memory use. After an unclean shutdown the saved state can still say discovering; the status action explains how to continue. Repeating discovery needs fresh, explicit consent:

```sh
agentmemory graph-index resume --allow-legacy-scan --json
```
