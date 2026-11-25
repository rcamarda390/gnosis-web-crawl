---
title: "Local evaluation baseline, 9 October 2026: Built daemon sample"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/benchmarks/2026-10-09-evaluation-baseline.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@1c2f0ad (2026-10-12)"
task: "Use Local evaluation baseline, 9 October 2026: Built daemon sample."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-benchmarks-2026-10-09-evaluation-baseline.md
  - by-subject/agentmemory/docs/agentmemory-docs-benchmarks-2026-10-09-evaluation-baseline-3.md
---

# Local evaluation baseline, 9 October 2026

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/benchmarks/2026-10-09-evaluation-baseline.md · Verified against: agentmemory@1c2f0ad (2026-10-12) · Last reviewed: 2026-11-25 · Task: Use Local evaluation baseline, 9 October 2026: Built daemon sample.

## Built daemon sample

The live comparison uses the first two questions per type (12 total), identical before/after selection, with a new disposable home and iii state for every question. This is a deterministic development sample, not a random estimate of the full dataset. The adapter stores complete sessions through /remember and queries full /search results; normal memory supersession stays enabled.

| Adapter | Before strict recall-all@5 | After strict recall-all@5 | After fractional recall@5 |
|---|---:|---:|---:|
| grep | 83.33% | 83.33% | 87.50% |
| agentmemory-bm25-component | 66.67% | 83.33% | 87.50% |
| agentmemory-http-bm25 | 66.67% | 83.33% | 85.42% |

Every live sample case completed without an operational error. The original 15-query coding fixture scored 15/15 strict recall for grep, the BM25 component, and the built daemon after the fix. It is saturated and should only be used as a smoke test.

## Lifecycle assertions and unresolved product bugs

The original coding-memory-lifecycle-v1 suite executed 11/11 checks: 9 passed, 2 failed. Its process exited nonzero.

Passed: positive recall; version supersession with stale evidence removed; forgetting with a positive witness and preserved neighboring memory; capture and source provenance; persistence after restart; abstention without memory; abstention with verified conflicting memories; creation/readback of an Action from retrieved text; sandbox cleanup.

Still failing:

1. Smart-search project filtering: a scoped request returns a known memory from another explicitly scoped project.
2. Durable-memory expansion: a compact mem_* hit cannot recover its stored full content through expandIds.

Existing contributor work covers these paths: [#869](https://github.com/rohitg00/agentmemory/pull/869), [#1091](https://github.com/rohitg00/agentmemory/pull/1091), and [#1230](https://github.com/rohitg00/agentmemory/pull/1230). Their implementations were not copied into this change. The combined fix in #1091 requires conflict resolution and current-base validation before merging. These regression results must turn green when that work lands; they are not hidden as expected failures.

The lifecycle reader is deterministic. It creates a real Action record with source IDs but does not execute a shell command or measure LLM task success.

## Validation and next gate

The required build, skills generation, docs sync, skills check and full local test sequence passed: 2,632 tests passed and four were skipped. Evaluation type checking and 22 focused harness tests passed. Two production ranking regressions are included in the full suite. Remote CI is a separate check.

Before a competitive claim: resolve the remaining lifecycle bugs; expand original coding tasks with a fixed reader and judge; freeze a held-out split and token budgets; add equivalent competitor adapters and credentials; then publish matched coverage, failures, phase costs and paired uncertainty. No claim is made from vendor headline scores or from this exposed development dataset.
