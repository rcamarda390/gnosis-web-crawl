---
title: "Changelog: Upgrade notes (cont. 2)"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Upgrade notes (cont. 2)."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-3.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-5.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Upgrade notes (cont. 2).

## Upgrade notes (cont. 2)

- OpenRouter retries an incomplete answer once. When an OpenRouter completion stops at the token limit, or stops with a blank answer, agentmemory retries once with max(4096, 2 × MAX_TOKENS) tokens, capped at 16384, within the same deadline. That can cost one more completion per incomplete answer on paid models; OPENROUTER_RETRY_INCOMPLETE=false turns it off. OPENROUTER_REASONING_EFFORT (max, xhigh, high, medium, low, minimal or none) sends OpenRouter's reasoning: { effort } field; when it is unset the request is unchanged. Gemini is unchanged (#1882, builds on #1860 by @tvd2, part of #808 by @lukeaus).
- status and doctor report a state store that is not on disk. For a managed engine, agentmemory status prints State store: <path> and exits 1 when the engine keeps state in memory: the state adapter is not file based, its file_path is relative, or no store file appeared after the worker ran past the flush window. doctor reports the same as state-store-not-persistent. Nothing changes when the store is healthy (#1880, fixes #913 reported by @DaveCole).
- Lessons. Replay import keeps whole sentences, so fewer lessons come out of each import. Re-importing the same session no longer reinforces its lessons, and a lesson with no reinforcements that sits at the 0.05 confidence floor, including one saved by hand, is now retired by the decay sweep. Re-importing a transcript without a sessionId merges into its earlier session instead of adding a copy. Fragments that older imports pinned with inflated reinforcements are counted by memory_diagnose (category lessons); memory_heal with categories: ["lessons"] resets them so the sweep retires them, and dryRun: true shows what it would change (#1886, part of #1292 reported by @ericwalisko).

## Added

- AGENTMEMORY_GRAPH_BUDGET_MS sets how long a search waits for its graph part, in whole milliseconds from 100 to 10000, default 500. When the budget runs out, mem::search returns graph_skipped: true and mem::smart-search returns graphSkipped: true, and the log line names the setting. The Compose project, docker-compose.yml, the Coolify manifest and worker-compose.yaml forward it (#1852).
- OPENROUTER_REASONING_EFFORT and OPENROUTER_RETRY_INCOMPLETE, see the upgrade notes (#1882).
- memory_diagnose and memory_heal handle the lessons category, see the upgrade notes (#1886).
- Benchmarks.npm run eval:longmemeval:qa, npm run eval:locomo and npm run eval:beam -- --tier 100K|500K|1M|10M run LongMemEval-S, LoCoMo-10 and BEAM end to end: retrieval, an answer model and the benchmark's own judge, with pinned and SHA256-checked datasets. Each run writes a manifest, per-question receipts and a summary that says whether the result is comparable with published scores. npm run eval:qa:smoke and npm run eval:beam -- --smoke run without an API key against a mock model. No real-model scores are published with this release (#1895, #1897).
