---
title: "agentmemory vsCognee"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/cognee
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsCognee."
relates_to:
---

# agentmemory vsCognee

> Source: https://www.agent-memory.dev/vs/cognee · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsCognee.

A release depends on a decision scattered across a ticket, a conversation and a patch. Which of those sources should your system connect first?

We haven’t run Cognee on our local test sets. [See measured comparisons](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

PrecisionMemBench External test by Tenure · 2 tools · September 2026

### Single-turn cases passed

- agentmemory9 / 770 / 43 active
- Cognee9 / 770 / 43 active

Tenure tested its own product alongside ten others. Only 43 of the 77 cases required a search for relevant memories. The full set also includes checks on structure and cases where returning nothing was correct.

Tenure tested [agentmemory 0.9.29](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/wrappers/agentmemory/docker-compose.yml#L6-L8). On a Kubernetes question it found the right memory first, but failed because it returned 17 unrelated memories too.

[Full results ↗](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/README.md#single-turn-results) [Kubernetes example ↗](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/test-results/baseline/retrieval-report-agentmemory.json#L185-L238)

## agentmemory vsCognee (continued 1)

| Topic | agentmemory | Cognee |
| --- | --- | --- |
| When to choose | Start at the patch, inspect its coding session and keep the lessons available to the next agent. | Model relationships across tickets, conversations and documents with a custom knowledge graph. |
| Deployment | [Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy) | [Local Python library, local UI or managed cloud Source for Cognee Deployment](https://docs.cognee.ai/cognee-cloud/overview) |
| Capture | [Hooks on supported agents, explicit writes over MCP or HTTP Source for agentmemory Capture](by-subject/agentmemory-site/general/agentmemory-site-agents.md) | [Ingest documents and sessions with custom entity models Source for Cognee Capture](https://github.com/topoteretes/cognee) |
| Retrieval | [BM25 without a model, graph matches and optional vectors Source for agentmemory Retrieval](https://github.com/rohitg00/agentmemory#search) | [Recall graph-linked passages with local or hosted models Source for Cognee Retrieval](https://github.com/topoteretes/cognee) |
| Storage | [File-backed state by default, optional Redis Source for agentmemory Storage](https://github.com/rohitg00/agentmemory#readme) | [Local storage or managed PostgreSQL per cloud workspace Source for Cognee Storage](https://docs.cognee.ai/cognee-cloud/overview) |
| Integrations | [Agent plugins, MCP and JSON over HTTP from Python, Go, Rust or TypeScript Source for agentmemory Integrations](https://github.com/rohitg00/agentmemory#programmatic-access) | [Python, CLI, local UI and MCP service Source for Cognee Integrations](https://github.com/topoteretes/cognee) |
| License | [Apache 2.0. You cover hosting and any model usage. Source for agentmemory License](https://github.com/rohitg00/agentmemory/blob/main/LICENSE) | [Apache 2.0 project with separate cloud workspaces. Source for Cognee License](https://github.com/topoteretes/cognee) |

## agentmemory vsCognee (continued 2)

| Topic | agentmemory | Cognee |
| --- | --- | --- |
| Get started | [Install agentmemory →](by-subject/agentmemory-site/general/agentmemory-site-index.md) | [Cognee docs ↗](https://docs.cognee.ai/) |

agentmemory and Cognee compared
