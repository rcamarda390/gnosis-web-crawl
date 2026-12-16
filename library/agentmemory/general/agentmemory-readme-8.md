---
title: "agentmemory README: What's new in 0.9.36 (cont. 1)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: What's new in 0.9.36 (cont. 1)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-7.md
  - by-subject/agentmemory/general/agentmemory-readme-9.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: What's new in 0.9.36 (cont. 1).

## What's new in 0.9.36 (cont. 1)

This component test measures retrieval from supplied sessions. Full-system answer quality, hybrid retrieval and competitor rankings require separate evaluations. [Read the complete results, including the smaller coding fixture, limitations and reproduction steps](https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/benchmarks/2026-10-28-retrieval-evaluation.md).

<h2 id="vs-competitors"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-competitors.svg"><img src="assets/tags/section-competitors.svg" alt="vs Competitors" height="32" /></picture></h2>

AgentMemory is built for the coding workflow you already have. Capture supported agent activity automatically, share project history across tools, retrieve scoped memories, and inspect the original sources in a local viewer. Lessons, actions, versioned memories and import/export ship in the Apache-2.0 project; keyword recall needs no account or model API key.

Choose by workload and deployment. Other products also offer local deployment or agent plugins, so those alone are not useful differentiators.

## What's new in 0.9.36 (cont. 2)

| Project | Best starting point for |
|---|---|
| AgentMemory | Shared local memory for existing coding agents, automatic capture, scoped recall and a live viewer |
| [Mem0](https://docs.mem0.ai/introduction) | Memory APIs, hosted or self-hosted, with SDKs and agent plugins |
| [Supermemory](https://supermemory.ai/docs/self-hosting/overview) | Memory and document context through a hosted API or local server |
| [Hindsight](https://hindsight.ai/oss) | Retaining and reflecting on past experiences in a memory bank |
| [LangGraph Store](https://docs.langchain.com/oss/python/langgraph/stores) | Sharing application data across graph threads |
| [Zep / Graphiti](https://github.com/getzep/graphiti) | Enterprise context and temporal knowledge graphs |
| [Letta](https://docs.letta.com/) | Building stateful agents with their own managed memory |
| [Cognee](https://github.com/topoteretes/cognee) | Turning documents, code and conversations into searchable knowledge |
| [claude-mem](https://github.com/thedotmack/claude-mem) | Capturing and summarizing coding sessions across supported agents |

[Compare measured evidence coverage](by-subject/agentmemory-site/general/agentmemory-site-vs.md) on the same questions, then check the [test setup and limitations](by-subject/agentmemory/docs/agentmemory-docs-benchmarks-readme.md). The [comparison guide](https://github.com/rohitg00/agentmemory/blob/v0.9.36/benchmark/COMPARISON.md) separates retrieval measurements from deployment and integration choices.

<h2 id="quick-start"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-quickstart.svg"><img src="assets/tags/section-quickstart.svg" alt="Quick Start" height="32" /></picture></h2>

## Try a sample session

```bash
# Terminal 1: start the server
npx -y @agentmemory/agentmemory@latest

# Terminal 2: seed sample data and see recall in action
npx -y @agentmemory/agentmemory@latest demo
```

Use a test store for this example. demo writes 3 persistent sessions (JWT auth, N+1 query fix, rate limiting) and runs searches against them. Keyless installs disable vectors, so the mem::search keyword queries should hit through BM25 while database performance optimization can return zero. smart-search may additionally return structural graph matches when graph data exists. To make the semantic query find the N+1 fix through vectors, set EMBEDDING_PROVIDER=local, restart, and allow the first model download to finish.

Open http://localhost:3113 to watch the memory build live.
