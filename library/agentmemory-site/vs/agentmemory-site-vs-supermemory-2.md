---
title: "agentmemory vsSupermemory: Single-turn cases passed"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/supermemory
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsSupermemory: Single-turn cases passed."
relates_to:
  - by-subject/agentmemory-site/vs/agentmemory-site-vs-supermemory.md
---

# agentmemory vsSupermemory

> Source: https://www.agent-memory.dev/vs/supermemory · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsSupermemory: Single-turn cases passed.

## Single-turn cases passed

- Supermemory15 / 772 / 43 active
- agentmemory9 / 770 / 43 active

Tenure tested its own product alongside ten others. Only 43 of the 77 cases required a search for relevant memories. The full set also includes checks on structure and cases where returning nothing was correct.

Tenure tested [agentmemory 0.9.29](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/wrappers/agentmemory/docker-compose.yml#L6-L8). On a Kubernetes question it found the right memory first, but failed because it returned 17 unrelated memories too.

[Full results ↗](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/README.md#single-turn-results) [Kubernetes example ↗](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/test-results/baseline/retrieval-report-agentmemory.json#L185-L238)

## Single-turn cases passed (cont. 1)

| Topic | agentmemory | Supermemory |
| --- | --- | --- |
| When to choose | Trace a change from the original prompt to the files touched and the lesson the agent saved. | Bring documents from Drive or Notion into a hosted search API alongside user profiles. |
| Deployment | [Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy) | [Hosted platform or a local server binary Source for Supermemory Deployment](https://supermemory.ai/docs/self-hosting/overview) |
| Capture | [Hooks on supported agents, explicit writes over MCP or HTTP Source for agentmemory Capture](by-subject/agentmemory-site/general/agentmemory-site-agents.md) | [Document API on both editions, connected apps on the platform Source for Supermemory Capture](https://supermemory.ai/docs/self-hosting/overview) |
| Retrieval | [BM25 without a model, graph matches and optional vectors Source for agentmemory Retrieval](https://github.com/rohitg00/agentmemory#search) | [Hybrid search and profiles within a namespace Source for Supermemory Retrieval](https://supermemory.ai/docs/self-hosting/overview) |
| Storage | [File-backed state by default, optional Redis Source for agentmemory Storage](https://github.com/rohitg00/agentmemory#readme) | [Embedded graph and local embeddings on the self-hosted server Source for Supermemory Storage](https://supermemory.ai/docs/self-hosting/overview) |
| Integrations | [Agent plugins, MCP and JSON over HTTP from Python, Go, Rust or TypeScript Source for agentmemory Integrations](https://github.com/rohitg00/agentmemory#programmatic-access) | [SDKs for both editions, MCP and cloud connectors on the platform Source for Supermemory Integrations](https://supermemory.ai/docs/self-hosting/overview) |

## Single-turn cases passed (cont. 2)

| Topic | agentmemory | Supermemory |
| --- | --- | --- |
| License | [Apache 2.0. You cover hosting and any model usage. Source for agentmemory License](https://github.com/rohitg00/agentmemory/blob/main/LICENSE) | [Proprietary server with a capped free local edition. Separate hosted plans. Source for Supermemory License](https://supermemory.ai/docs/self-hosting/overview) |
| Get started | [Install agentmemory →](by-subject/agentmemory-site/general/agentmemory-site-index.md) | [Supermemory docs ↗](https://supermemory.ai/docs/self-hosting/overview) |

agentmemory and Supermemory compared
