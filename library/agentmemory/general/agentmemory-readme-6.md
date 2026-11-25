---
title: "agentmemory README: What's new in 0.9.33"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: What's new in 0.9.33."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-5.md
  - by-subject/agentmemory/general/agentmemory-readme-7.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: What's new in 0.9.33.

## What's new in 0.9.33

- Large stores keep working: state reads page, so scopes above 64 MiB no longer fail, on iii 0.25.1.
- Better recall: saved memories are no longer capped at three per search, and evicted memories leave the indexes.
- Hooks reach the model: PreToolUse context arrives in the hook envelope, scoped to the current project.
- Steadier providers: placeholder keys count as unset, and the circuit breaker resets on success.

[Release notes and contributor credits](https://github.com/rohitg00/agentmemory/releases/tag/v0.9.33).

<h2 id="benchmarks"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-benchmarks.svg"><img src="assets/tags/section-benchmarks.svg" alt="Benchmarks" height="32" /></picture></h2>

Useful recall without a model API. On LongMemEval-S, AgentMemory's keyless BM25 component found at least one relevant source for 96.2% of answerable questions and every required source for 84.7%.

| LongMemEval-S, top 5 distinct sessions | AgentMemory BM25 | Lexical baseline |
|---|---:|---:|
| Every required source found (strict recall-all@5) | 84.7% | 72.1% |
| At least one relevant source found (any-hit@5) | 96.2% | 88.7% |

That is 12.6 percentage points higher complete-source retrieval than the lexical baseline on the same inputs, with no embedding model or paid API. Measured on 2026-10-28: 500 questions per adapter, 470 answerable, 30 excluded from retrieval scoring, zero execution failures.

This component test measures retrieval from supplied sessions. Full-system answer quality, hybrid retrieval and competitor rankings require separate evaluations. [Read the complete results, including the smaller coding fixture, limitations and reproduction steps](by-subject/agentmemory/docs/agentmemory-docs-benchmarks-2026-10-28-retrieval-evaluation.md).

<h2 id="vs-competitors"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-competitors.svg"><img src="assets/tags/section-competitors.svg" alt="vs Competitors" height="32" /></picture></h2>

## What's new in 0.9.33 (cont. 1)

AgentMemory is built for the coding workflow you already have. Capture supported agent activity automatically, share project history across tools, retrieve scoped memories, and inspect the original sources in a local viewer. Lessons, actions, versioned memories and import/export ship in the Apache-2.0 project; keyword recall needs no account or model API key.

Choose by workload and deployment. Other products also offer local deployment or agent plugins, so those alone are not useful differentiators.

| Project | Best starting point for |
|---|---|
| AgentMemory | Shared local memory for existing coding agents, automatic capture, scoped recall and a live viewer |
| [Mem0](https://docs.mem0.ai/introduction) | Memory APIs, hosted or self-hosted, with SDKs and agent plugins |
| [Supermemory](https://supermemory.ai/docs/self-hosting/overview) | Memory and document context through a hosted API or local server |
| [Zep / Graphiti](https://github.com/getzep/graphiti) | Enterprise context and temporal knowledge graphs |
| [Letta](https://docs.letta.com/) | Building stateful agents with their own managed memory |
| [Cognee](https://github.com/topoteretes/cognee) | Turning documents, code and conversations into searchable knowledge |
| [claude-mem](https://github.com/thedotmack/claude-mem) | Capturing and summarizing coding sessions across supported agents |

[Detailed comparison and sources](https://github.com/rohitg00/agentmemory/blob/HEAD/benchmark/COMPARISON.md), checked 2026-10-28. Deployment options, provider costs and integrations vary; scores from different datasets and metrics are not a head-to-head ranking.

<h2 id="quick-start"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-quickstart.svg"><img src="assets/tags/section-quickstart.svg" alt="Quick Start" height="32" /></picture></h2>
