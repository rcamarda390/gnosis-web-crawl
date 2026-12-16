---
title: "agentmemory vsZep"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/zep
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsZep."
relates_to:
---

# agentmemory vsZep

> Source: https://www.agent-memory.dev/vs/zep · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsZep.

A team changes owners. You may need to find the commit that changed permissions or reconstruct the reporting structure at a point in time.

We haven’t run Zep on our local test sets. [See measured comparisons](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

PrecisionMemBench External test by Tenure · 2 tools · September 2026

### Single-turn cases passed

- agentmemory9 / 770 / 43 active
- Zep9 / 770 / 43 active

Tenure tested its own product alongside ten others. Only 43 of the 77 cases required a search for relevant memories. The full set also includes checks on structure and cases where returning nothing was correct.

Tenure tested [agentmemory 0.9.29](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/wrappers/agentmemory/docker-compose.yml#L6-L8). On a Kubernetes question it found the right memory first, but failed because it returned 17 unrelated memories too.

[Full results ↗](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/README.md#single-turn-results) [Kubernetes example ↗](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/test-results/baseline/retrieval-report-agentmemory.json#L185-L238)

## agentmemory vsZep (continued 1)

| Topic | agentmemory | Zep |
| --- | --- | --- |
| When to choose | Find the work behind a code change and carry its context across projects and sessions. | Serve governed enterprise context to applications. For a graph you build yourself, evaluate Graphiti separately. |
| Deployment | [Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy) | [Managed cloud or deployment in your own VPC Source for Zep Deployment](https://www.getzep.com/) |
| Capture | [Hooks on supported agents, explicit writes over MCP or HTTP Source for agentmemory Capture](by-subject/agentmemory-site/general/agentmemory-site-agents.md) | [Ingest application data into managed context graphs Source for Zep Capture](https://github.com/getzep/graphiti) |
| Retrieval | [BM25 without a model, graph matches and optional vectors Source for agentmemory Retrieval](https://github.com/rohitg00/agentmemory#search) | [Query context graphs that track changes over time Source for Zep Retrieval](https://github.com/getzep/graphiti) |
| Storage | [File-backed state by default, optional Redis Source for agentmemory Storage](https://github.com/rohitg00/agentmemory#readme) | [Zep’s managed graph database. Graphiti uses your own graph store. Source for Zep Storage](https://github.com/getzep/graphiti) |
| Integrations | [Agent plugins, MCP and JSON over HTTP from Python, Go, Rust or TypeScript Source for agentmemory Integrations](https://github.com/rohitg00/agentmemory#programmatic-access) | [SDKs for Python, TypeScript and Go Source for Zep Integrations](https://help.getzep.com/install-sdks) |
| License | [Apache 2.0. You cover hosting and any model usage. Source for agentmemory License](https://github.com/rohitg00/agentmemory/blob/main/LICENSE) | [Commercial service. The separate Graphiti framework is Apache 2.0. Source for Zep License](https://github.com/getzep/graphiti) |

## agentmemory vsZep (continued 2)

| Topic | agentmemory | Zep |
| --- | --- | --- |
| Get started | [Install agentmemory →](by-subject/agentmemory-site/general/agentmemory-site-index.md) | [Zep docs ↗](https://www.getzep.com/) |

agentmemory and Zep compared
