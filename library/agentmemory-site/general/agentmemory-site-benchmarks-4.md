---
title: "Agent memory benchmarks: Methods and earlier runs (cont. 2)"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/benchmarks
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Agent memory benchmarks: Methods and earlier runs (cont. 2)."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-benchmarks.md
  - by-subject/agentmemory-site/general/agentmemory-site-benchmarks-3.md
---

# Agent memory benchmarks

> Source: https://www.agent-memory.dev/benchmarks · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent memory benchmarks: Methods and earlier runs (cont. 2).

## Methods and earlier runs (cont. 2)

- The earlier [hybrid LongMemEval experiment](https://github.com/rohitg00/agentmemory/blob/main/benchmark/LONGMEMEVAL.md) used a different input pipeline and any-hit scoring.
- The [token experiment](https://github.com/rohitg00/agentmemory/blob/main/benchmark/REAL-EMBEDDINGS.md) and [coding-session benchmark](https://github.com/rohitg00/agentmemory/blob/main/docs/benchmarks/2026-05-20-coding-agent-life-v1.md) cover specific workloads.
- [Capture budgets](https://github.com/rohitg00/agentmemory/blob/main/benchmark/capture-costs-budgets.json) set machine-dependent regression limits.
- See the [live evaluation suites](https://github.com/rohitg00/agentmemory/blob/main/eval/README.md), [release gate](https://github.com/rohitg00/agentmemory/tree/main/scripts/release-gate) and [release notes](https://github.com/rohitg00/agentmemory/releases) for runtime behavior.

For local retrieval across products, see [LoCoMo and HotpotQA comparisons](by-subject/agentmemory-site/general/agentmemory-site-vs.md).
