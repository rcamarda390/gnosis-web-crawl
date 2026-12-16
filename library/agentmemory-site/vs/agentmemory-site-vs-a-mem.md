---
title: "agentmemory vsA-MEM"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/a-mem
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsA-MEM."
relates_to:
---

# agentmemory vsA-MEM

> Source: https://www.agent-memory.dev/vs/a-mem · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsA-MEM.

A research agent adds a paper that changes the interpretation of an earlier one. How should it update the notes it already has?

We haven’t run A-MEM on our local test sets. [See measured comparisons](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

PrecisionMemBench External test by Tenure · 2 tools · September 2026

### Single-turn cases passed

- agentmemory9 / 770 / 43 active
- A-MEM7 / 770 / 43 active

Tenure tested its own product alongside ten others. Only 43 of the 77 cases required a search for relevant memories. The full set also includes checks on structure and cases where returning nothing was correct.

Tenure tested [agentmemory 0.9.29](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/wrappers/agentmemory/docker-compose.yml#L6-L8). On a Kubernetes question it found the right memory first, but failed because it returned 17 unrelated memories too.

[Full results ↗](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/README.md#single-turn-results) [Kubernetes example ↗](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/test-results/baseline/retrieval-report-agentmemory.json#L185-L238)

## agentmemory vsA-MEM (continued 1)

| Topic | agentmemory | A-MEM |
| --- | --- | --- |
| When to choose | Keep the commands, observations and results behind an experiment available to the next coding agent. | Build a Python experiment that updates tags and links on prior notes when new evidence arrives. |
| Deployment | [Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy) | [Python package installed from the research repository Source for A-MEM Deployment](https://github.com/agiresearch/A-mem) |
| Capture | [Hooks on supported agents, explicit writes over MCP or HTTP Source for agentmemory Capture](by-subject/agentmemory-site/general/agentmemory-site-agents.md) | [Generate context and tags for new notes and link them to earlier ones Source for A-MEM Capture](https://github.com/agiresearch/A-mem) |
| Retrieval | [BM25 without a model, graph matches and optional vectors Source for agentmemory Retrieval](https://github.com/rohitg00/agentmemory#search) | [Search for semantically similar notes and return a chosen number of results Source for A-MEM Retrieval](https://github.com/agiresearch/A-mem) |
| Storage | [File-backed state by default, optional Redis Source for agentmemory Storage](https://github.com/rohitg00/agentmemory#readme) | [ChromaDB for vector search and note metadata Source for A-MEM Storage](https://github.com/agiresearch/A-mem) |
| Integrations | [Agent plugins, MCP and JSON over HTTP from Python, Go, Rust or TypeScript Source for agentmemory Integrations](https://github.com/rohitg00/agentmemory#programmatic-access) | [Python interface with OpenAI and Ollama backends Source for A-MEM Integrations](https://github.com/agiresearch/A-mem) |
| License | [Apache 2.0. You cover hosting and any model usage. Source for agentmemory License](https://github.com/rohitg00/agentmemory/blob/main/LICENSE) | [MIT for the research implementation. Source for A-MEM License](https://github.com/agiresearch/A-mem) |

## agentmemory vsA-MEM (continued 2)

| Topic | agentmemory | A-MEM |
| --- | --- | --- |
| Get started | [Install agentmemory →](by-subject/agentmemory-site/general/agentmemory-site-index.md) | [A-MEM docs ↗](https://github.com/agiresearch/A-mem) |

agentmemory and A-MEM compared
