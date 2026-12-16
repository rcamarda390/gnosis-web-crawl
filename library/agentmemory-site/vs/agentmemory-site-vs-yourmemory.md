---
title: "agentmemory vsYourMemory"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/yourmemory
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsYourMemory."
relates_to:
---

# agentmemory vsYourMemory

> Source: https://www.agent-memory.dev/vs/yourmemory · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsYourMemory.

A temporary fix for a build script keeps appearing in unrelated projects. When should an agent bring it back?

We haven’t run YourMemory on our local test sets. [See measured comparisons](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

PrecisionMemBench External test by Tenure · 2 tools · September 2026

### Single-turn cases passed

- YourMemory21 / 770 / 43 active
- agentmemory9 / 770 / 43 active

Tenure tested its own product alongside ten others. Only 43 of the 77 cases required a search for relevant memories. The full set also includes checks on structure and cases where returning nothing was correct.

Tenure tested [agentmemory 0.9.29](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/wrappers/agentmemory/docker-compose.yml#L6-L8). On a Kubernetes question it found the right memory first, but failed because it returned 17 unrelated memories too.

[Full results ↗](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/README.md#single-turn-results) [Kubernetes example ↗](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/test-results/baseline/retrieval-report-agentmemory.json#L185-L238)

## agentmemory vsYourMemory (continued 1)

| Topic | agentmemory | YourMemory |
| --- | --- | --- |
| When to choose | Replay the original build session to check what failed and which command fixed it. | Give older fixes less weight over time and boost memories tied to the directory you are working in. |
| Deployment | [Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy) | [Local Python server or standalone binary Source for YourMemory Deployment](https://github.com/sachitrafa/YourMemory) |
| Capture | [Hooks on supported agents, explicit writes over MCP or HTTP Source for agentmemory Capture](by-subject/agentmemory-site/general/agentmemory-site-agents.md) | [Store facts over MCP with importance levels and optional file paths Source for YourMemory Capture](https://github.com/sachitrafa/YourMemory) |
| Retrieval | [BM25 without a model, graph matches and optional vectors Source for agentmemory Retrieval](https://github.com/rohitg00/agentmemory#search) | [Combine BM25, vector search and graph links with memory decay Source for YourMemory Retrieval](https://github.com/sachitrafa/YourMemory) |
| Storage | [File-backed state by default, optional Redis Source for agentmemory Storage](https://github.com/rohitg00/agentmemory#readme) | [DuckDB locally or PostgreSQL with pgvector Source for YourMemory Storage](https://github.com/sachitrafa/YourMemory) |
| Integrations | [Agent plugins, MCP and JSON over HTTP from Python, Go, Rust or TypeScript Source for agentmemory Integrations](https://github.com/rohitg00/agentmemory#programmatic-access) | [MCP clients, HTTP API and a model proxy Source for YourMemory Integrations](https://github.com/sachitrafa/YourMemory) |

## agentmemory vsYourMemory (continued 2)

| Topic | agentmemory | YourMemory |
| --- | --- | --- |
| License | [Apache 2.0. You cover hosting and any model usage. Source for agentmemory License](https://github.com/rohitg00/agentmemory/blob/main/LICENSE) | [CC BY-NC 4.0. Commercial use requires a separate agreement. Source for YourMemory License](https://github.com/sachitrafa/YourMemory/blob/main/LICENSE) |
| Get started | [Install agentmemory →](by-subject/agentmemory-site/general/agentmemory-site-index.md) | [YourMemory docs ↗](https://github.com/sachitrafa/YourMemory) |

agentmemory and YourMemory compared
