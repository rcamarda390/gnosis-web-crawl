---
title: "Troubleshooting: Common failures (cont. 6)"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/troubleshooting.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Troubleshooting: Common failures (cont. 6)."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting-3.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting-5.md
---

# Troubleshooting

> Source: https://www.agent-memory.dev/docs/troubleshooting.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Troubleshooting: Common failures (cont. 6).

## Common failures (cont. 6)

> [accordion] Persisted vector checkpoint is unavailable
>
> The full message is Vector recovery paused until restart: Persisted vector checkpoint is unavailable. The viewer shows it on the Vector save row, and the backfill state is paused.
>
> At start, agentmemory reads the saved vector index from the state store. This message means that the read failed, or that an older saved index could not be read or moved to the current format. agentmemory then pauses vector recovery for this run. It does not delete the saved vectors and it does not start a backfill, because it cannot tell which records already have vectors.
>
> * Keyword search still works.
> * New records still get vectors.
> * Restart agentmemory to try the read again. On a slow or cold start the state worker can answer late; see "Waiting for the state worker at boot" on this page.
> * If the message returns after each restart, read the worker log for index persistence warnings. They name the read that fails.
>
> AGENTMEMORY_VECTOR_BACKFILL=all does not clear this state. It applies only after the saved index loads.

## Common failures (cont. 7)

> [accordion] Vector backfill is paused or waiting
>
> GET /agentmemory/status reports index.vectorBackfillState. The viewer shows the same value on the Waiting for embeddings row.
>
> | State | Meaning | What to do |
> | - | - | - |
> | waiting-for-opt-in | Records lack vectors and nothing is embedded yet | Set AGENTMEMORY_VECTOR_BACKFILL=all and restart. Each start processes at most AGENTMEMORY_VECTOR_BACKFILL_MAX records (default 500) |
> | running | Missing vectors are being embedded in the background | Wait. If agentmemory stops first, the work continues on the next start |
> | paused | The embedding provider did not return vectors, or vector recovery could not start in this run | Check EMBEDDING_PROVIDER, its key, and the worker log. The remaining records are tried again on the next start |
> | idle | No backfill work is pending | Nothing |
>
> Set AGENTMEMORY_VECTOR_BACKFILL=all when you turned on an embedding provider after you already had records, or after an import. Without it, only new records get vectors. A full backfill calls your embedding provider for every record that lacks a vector, so a cloud provider bills for it.
>
> AGENTMEMORY_DROP_STALE_INDEX=true is a different setting. It discards the saved vectors when the embedding dimension changed. Do not set it to fix a paused backfill.

## Common failures (cont. 8)

> [accordion] Provenance compaction: deferred
>
> deferred is the normal state. It is not an error. Provenance compaction is a one-time maintenance pass for stores made by older versions. It trims each graph node and edge to its newest 32 source observation ids. The pass has to read complete old graph scopes, so agentmemory does not run it at start.
>
> The pass trims lists of source ids only. It does not delete memories or observations, so it is not a way to clean up the store. Run it only if graph search is slow on an old store:
>
> ```bash theme={"dark"}
> curl -X POST http://localhost:3111/agentmemory/graph/compact \
>   -H "Authorization: Bearer $(cat ~/.agentmemory/secret)" \
>   -H 'Content-Type: application/json' \
>   -d '{}'
> ```
>
> To remove data and get disk space back, delete records instead. See [Update and delete memories](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-update-memories.md) and [Governance](by-subject/agentmemory-site/docs/agentmemory-site-docs-governance.md).

> [accordion] Compose exited with code 1
>
> The engine process stopped during start. The CLI prints the captured output under engine stderr, then a Troubleshooting note with the common causes.
>
> 1. Run the start again with --verbose. Read the lines above the error and the file <data dir>/compose/compose-daemon.log.
> 2. Run agentmemory doctor. The engine-version-mismatch check installs the pinned engine into ~/.agentmemory/bin again. See [Doctor checks](by-subject/agentmemory-site/docs/agentmemory-site-docs-doctor.md).
> 3. Check that the REST port is free. If another process uses port 3111, stop it or start with --port <N>.
> 4. If the output names the worker registry, see the next item.
