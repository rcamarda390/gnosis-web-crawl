---
title: "Retrieval evaluation, 2026-10-28: Receipts and scope"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/benchmarks/2026-10-28-retrieval-evaluation.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use Retrieval evaluation, 2026-10-28: Receipts and scope."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-benchmarks-2026-10-28-retrieval-evaluation.md
---

# Retrieval evaluation, 2026-10-28

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/benchmarks/2026-10-28-retrieval-evaluation.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use Retrieval evaluation, 2026-10-28: Receipts and scope.

## Receipts and scope

- [LongMemEval summary](https://github.com/rohitg00/agentmemory/blob/HEAD/docs/benchmarks/receipts/2026-10-28/longmemeval/summary.json) and [manifest](https://github.com/rohitg00/agentmemory/blob/HEAD/docs/benchmarks/receipts/2026-10-28/longmemeval/manifest.json).
- [LongMemEval per-question scores](https://github.com/rohitg00/agentmemory/blob/HEAD/docs/benchmarks/receipts/2026-10-28/longmemeval/scores.ndjson.gz) and [returned-source evidence](https://github.com/rohitg00/agentmemory/blob/HEAD/docs/benchmarks/receipts/2026-10-28/longmemeval/evidence.ndjson.gz).
- [Coding summary](https://github.com/rohitg00/agentmemory/blob/HEAD/docs/benchmarks/receipts/2026-10-28/coding/summary.json), [manifest](https://github.com/rohitg00/agentmemory/blob/HEAD/docs/benchmarks/receipts/2026-10-28/coding/manifest.json), [scores](https://github.com/rohitg00/agentmemory/blob/HEAD/docs/benchmarks/receipts/2026-10-28/coding/scores.ndjson.gz), and [evidence](https://github.com/rohitg00/agentmemory/blob/HEAD/docs/benchmarks/receipts/2026-10-28/coding/evidence.ndjson.gz).

Receipts contain public fixture identifiers, content hashes and scores, without transcript text or personal memory data. Decompress the NDJSON with gzip -dc <file>.

These results do not establish a speedup or accuracy gain over 0.9.30. The historical [hybrid LongMemEval report](https://github.com/rohitg00/agentmemory/blob/HEAD/benchmark/LONGMEMEVAL.md) used any-hit scoring and a different input pipeline; its 95.2% headline cannot be compared to strict recall-all here. The [v0.6.0 token experiment](https://github.com/rohitg00/agentmemory/blob/HEAD/benchmark/REAL-EMBEDDINGS.md) and [May coding benchmark](by-subject/agentmemory/docs/agentmemory-docs-benchmarks-2026-05-20-coding-agent-life-v1.md) remain historical measurements, not 0.9.31 guarantees. No third-party memory product was run in this evaluation.

## What changed in 0.9.31

The [release notes](https://github.com/rohitg00/agentmemory/releases/tag/v0.9.31) document scoped saved-memory recall, incremental session summaries, paged exports, validated imports, native Pi/OMP/DeepSeek Harness integrations, Cursor workspace attribution, and compression/recovery fixes. These are implementation improvements. Lifecycle correctness and packaged startup/restart behavior are tested separately by the [evaluation suites](https://github.com/rohitg00/agentmemory/blob/HEAD/eval/README.md) and [release gate](https://github.com/rohitg00/agentmemory/blob/HEAD/scripts/release-gate/); this component run does not certify them.
