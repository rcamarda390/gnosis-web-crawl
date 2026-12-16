---
title: "agentmemory vsTenure"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/tenure
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsTenure."
relates_to:
---

# agentmemory vsTenure

> Source: https://www.agent-memory.dev/vs/tenure · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsTenure.

Two teams use different release rules. Where should an agent look up which rule applies to the repository it just opened?

We haven’t run Tenure on our local test sets. [See measured comparisons](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

PrecisionMemBench External test by Tenure · 2 tools · September 2026

### Single-turn cases passed

- Tenure77 / 7743 / 43 active
- agentmemory9 / 770 / 43 active

Tenure tested its own product alongside ten others. Only 43 of the 77 cases required a search for relevant memories. The full set also includes checks on structure and cases where returning nothing was correct.

Tenure tested [agentmemory 0.9.29](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/wrappers/agentmemory/docker-compose.yml#L6-L8). On a Kubernetes question it found the right memory first, but failed because it returned 17 unrelated memories too.

[Full results ↗](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/README.md#single-turn-results) [Kubernetes example ↗](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/test-results/baseline/retrieval-report-agentmemory.json#L185-L238)

## agentmemory vsTenure (continued 1)

| Topic | agentmemory | Tenure |
| --- | --- | --- |
| When to choose | Inspect the last release session and reuse its deployment commands from your existing agent. | Route model requests through a proxy that applies project and team rules with optional human approval. |
| Deployment | [Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy) | [Local model proxy or Kubernetes deployment with Helm Source for Tenure Deployment](https://github.com/tenurehq/tenure) |
| Capture | [Hooks on supported agents, explicit writes over MCP or HTTP Source for agentmemory Capture](by-subject/agentmemory-site/general/agentmemory-site-agents.md) | [Extract decisions from conversations and tool outputs Source for Tenure Capture](https://github.com/tenurehq/tenure) |
| Retrieval | [BM25 without a model, graph matches and optional vectors Source for agentmemory Retrieval](https://github.com/rohitg00/agentmemory#search) | [Inject current decisions within project, team or user scopes Source for Tenure Retrieval](https://github.com/tenurehq/tenure) |
| Storage | [File-backed state by default, optional Redis Source for agentmemory Storage](https://github.com/rohitg00/agentmemory#readme) | [Local state with versioned decisions and an audit trail Source for Tenure Storage](https://github.com/tenurehq/tenure) |
| Integrations | [Agent plugins, MCP and JSON over HTTP from Python, Go, Rust or TypeScript Source for agentmemory Integrations](https://github.com/rohitg00/agentmemory#programmatic-access) | [OpenAI-compatible clients, Claude Code and VS Code Source for Tenure Integrations](https://github.com/tenurehq/tenure) |
| License | [Apache 2.0. You cover hosting and any model usage. Source for agentmemory License](https://github.com/rohitg00/agentmemory/blob/main/LICENSE) | [MIT for the proxy project. Source for Tenure License](https://github.com/tenurehq/tenure) |

## agentmemory vsTenure (continued 2)

| Topic | agentmemory | Tenure |
| --- | --- | --- |
| Get started | [Install agentmemory →](by-subject/agentmemory-site/general/agentmemory-site-index.md) | [Tenure docs ↗](https://github.com/tenurehq/tenure) |

agentmemory and Tenure compared
