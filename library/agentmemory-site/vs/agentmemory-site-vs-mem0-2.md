---
title: "agentmemory vsMem0: Single-turn cases passed"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/mem0
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsMem0: Single-turn cases passed."
relates_to:
  - by-subject/agentmemory-site/vs/agentmemory-site-vs-mem0.md
---

# agentmemory vsMem0

> Source: https://www.agent-memory.dev/vs/mem0 · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsMem0: Single-turn cases passed.

## Single-turn cases passed

- agentmemory9 / 770 / 43 active
- Mem09 / 770 / 43 active

Tenure tested its own product alongside ten others. Only 43 of the 77 cases required a search for relevant memories. The full set also includes checks on structure and cases where returning nothing was correct.

Tenure tested [agentmemory 0.9.29](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/wrappers/agentmemory/docker-compose.yml#L6-L8). On a Kubernetes question it found the right memory first, but failed because it returned 17 unrelated memories too.

[Full results ↗](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/README.md#single-turn-results) [Kubernetes example ↗](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/test-results/baseline/retrieval-report-agentmemory.json#L185-L238)

## Single-turn cases passed (cont. 1)

| Topic | agentmemory | Mem0 |
| --- | --- | --- |
| When to choose | Keep the implementation, tests and decisions together when you hand a repository to another agent. | Save preferences against user IDs and look them up from a product you already run. |
| Deployment | [Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy) | [In-process library, self-hosted server or managed platform Source for Mem0 Deployment](https://github.com/mem0ai/mem0) |
| Capture | [Hooks on supported agents, explicit writes over MCP or HTTP Source for agentmemory Capture](by-subject/agentmemory-site/general/agentmemory-site-agents.md) | [Add messages through an SDK or use a coding agent plugin Source for Mem0 Capture](https://docs.mem0.ai/introduction) |
| Retrieval | [BM25 without a model, graph matches and optional vectors Source for agentmemory Retrieval](https://github.com/rohitg00/agentmemory#search) | [Search memories by query within a user’s history Source for Mem0 Retrieval](https://github.com/mem0ai/mem0) |
| Storage | [File-backed state by default, optional Redis Source for agentmemory Storage](https://github.com/rohitg00/agentmemory#readme) | [Local Qdrant and SQLite in the library, Postgres with pgvector in the server Source for Mem0 Storage](https://docs.mem0.ai/open-source/overview) |
| Integrations | [Agent plugins, MCP and JSON over HTTP from Python, Go, Rust or TypeScript Source for agentmemory Integrations](https://github.com/rohitg00/agentmemory#programmatic-access) | [Python and JavaScript clients, API and agent plugins Source for Mem0 Integrations](https://docs.mem0.ai/introduction) |
| License | [Apache 2.0. You cover hosting and any model usage. Source for agentmemory License](https://github.com/rohitg00/agentmemory/blob/main/LICENSE) | [Apache 2.0 library. Managed service available separately. Source for Mem0 License](https://github.com/mem0ai/mem0) |

## Single-turn cases passed (cont. 2)

| Topic | agentmemory | Mem0 |
| --- | --- | --- |
| Get started | [Install agentmemory →](by-subject/agentmemory-site/general/agentmemory-site-index.md) | [Mem0 docs ↗](https://docs.mem0.ai/introduction) |

agentmemory and Mem0 compared
