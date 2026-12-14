---
title: "Source retention and vector recovery: Resuming missing vector coverage"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/reliability/source-and-vector-recovery.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Source retention and vector recovery: Resuming missing vector coverage."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-reliability-source-and-vector-recovery.md
  - by-subject/agentmemory/docs/agentmemory-docs-reliability-source-and-vector-recovery-3.md
---

# Source retention and vector recovery

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/reliability/source-and-vector-recovery.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Source retention and vector recovery: Resuming missing vector coverage.

## Resuming missing vector coverage

A full-store recovery marker stays in StateKV until the planned recovery is complete and its vector checkpoint succeeds. The checkpoint retains the active cutoff and widens its fallback to full recovery before completion, so a crash during marker deletion cannot lose a queued record whose timestamp moved backwards. Coverage is checked again after deletion, including snapshot replacements that keep old timestamps. Dimension resets and unreadable or wrong-dimension pending entries require full recovery. They no longer reuse the discarded checkpoint's timestamp as a cutoff.

Full recovery requires AGENTMEMORY_VECTOR_BACKFILL=all on each start. Each start processes at most AGENTMEMORY_VECTOR_BACKFILL_MAX missing records (default 500); remaining records stay pending and resume on the next start. A start means a new worker process: run agentmemory stop, then start it again. Starting the CLI while the daemon is running attaches to the running worker and does not resume the backfill. Status reports the backfill as paused with this reason until then. Existing vectors are reused. After completion, the checkpoint conservatively retains full recovery intent until a later ordinary checkpoint clears it, including after incremental recovery. If the process restarts before then, newly missing historical vectors still require the full-recovery opt-in; already-covered records incur no embedding calls. Removing the opt-in pauses old-record embeddings, and keyword search remains available. Explicit all-mode also checks old missing records in checkpoints created before this recovery marker existed.

## Resuming missing vector coverage (cont. 1)

Incremental recovery plans only records after its saved cutoff and processes successive bounded batches without requiring full-recovery opt-in for that run. Before embeddings start, it saves full restart intent. If a queued record is replaced with an older timestamp, that ID stays in the active coverage check. An interrupted incremental run therefore requires full-recovery opt-in on the next start; this prevents historical replacements from disappearing behind the old cutoff. If the restart intent cannot be saved, background embeddings and vector checkpoints stay paused. Provider failures, incomplete source scans and failed vector checkpoints retain recovery intent. A failed recovery-marker read or write pauses vector checkpoints and backfill until restart, preserving the previous cutoff while keyword search and source capture stay available. Repair access to the state store and restart to retry. The marker uses the existing index state scope and accepts the previous incremental marker format.

Run npm run test:vector-recovery:packaged -- --tarball /path/to/package.tgz --engine /path/to/iii after building and packing. The gate installs the tarball in an isolated home, runs the pinned native engine and a deterministic local embedding endpoint, and checks full recovery across forced restarts, opt-in withdrawal, provider outage, dimension changes, an empty saved checkpoint, an absent marker with checkpoint recovery intent, writes during backfill, and keyword search plus capture during recovery quarantine. --dependencies /path/to/node_modules reuses cached dependencies for offline runs; it does not establish clean-install compatibility.
