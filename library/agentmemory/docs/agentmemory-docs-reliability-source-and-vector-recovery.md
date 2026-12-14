---
title: "Source retention and vector recovery"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/reliability/source-and-vector-recovery.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Source retention and vector recovery."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-reliability-source-and-vector-recovery-2.md
---

# Source retention and vector recovery

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/reliability/source-and-vector-recovery.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Source retention and vector recovery.

Compressed observations retain sanitized source fields for replay and export. The source lives in the same observation row and follows its deletion lifecycle. Search, context expansion, observation listings, shared feeds, and compressed live updates continue to return summaries without the retained source.

## Storage and token bounds

Each serialized source is capped at 16 KiB, including its metadata. Oversized fields retain a prefix and set truncated: true; originalBytes records the source size before truncation. Previously discarded source cannot be reconstructed. Replay reports source availability and truncation separately for every observation.

Live compression and imports allocate new source from an 8 MiB session budget after subtracting already-retained source. Available response space can reduce that budget further. Existing source above the allowance is preserved, with no additional source allocated; it is not retroactively capped. Imports report sourceTruncated and sourceOmitted; omission preserves the summary when even source metadata will not fit. A batch that already fits keeps its source unchanged. Live writes and imports share the existing per-session write lock while checking the budget and writing observations. Model calls happen outside the compression write lock. JSONL observation writes run in sequential batches of 20.

These locks coordinate one worker process. They do not provide distributed transactions. JSONL imports commit one file at a time, so a rejected later file can leave earlier files imported. Raising the ordinary capture limit of 500 observations does not raise the retained-source allowance; summary data and temporary raw observations have separate storage and response-size requirements.

Failed opt-in model compression keeps a searchable synthetic observation and retryable status. See [compression recovery](by-subject/agentmemory/docs/agentmemory-docs-reliability-compression-recovery.md) for scoped inspection and explicit retries of failed or legacy raw observations.

Retention adds storage and serialization work. It does not enable model compression, inject extra source into ordinary recall, or add a queue. Explicit replay and export responses can be larger and can consume agent context if an agent requests them.

## First checkpoint and crash window

A fresh vector index schedules its first checkpoint within five seconds of completed vector work, or sooner when the configured interval requires it. Subsequent checkpoints use the configured interval, which defaults to 600,000 ms. Saves write changed vector entries with bounded concurrency rather than rewriting the full index per observation.

Five seconds is a scheduling bound, not a disk-durability guarantee. Pending vector changes are also recorded separately in the state store; startup can replay persisted entries without embedding them again. Checkpoint writes clear the pending entries they cover. Both the log and checkpoints are subject to the storage backend's persistence window, so a crash can still lose a change not yet persisted.

Status distinguishes active vector backfill from backfill waiting for explicit opt-in. Missing vectors do not silently trigger unlimited embedding calls. Keyword recovery remains independent of vector coverage.
