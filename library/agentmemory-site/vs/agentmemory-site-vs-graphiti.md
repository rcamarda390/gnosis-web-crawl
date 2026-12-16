---
title: "agentmemory vsGraphiti"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/graphiti
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsGraphiti."
relates_to:
---

# agentmemory vsGraphiti

> Source: https://www.agent-memory.dev/vs/graphiti · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsGraphiti.

A customer changed plans halfway through a billing cycle. Do you need the code that handled the upgrade or the plan in effect on a particular day?

We haven’t run Graphiti on our local test sets. [See measured comparisons](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

## agentmemory vsGraphiti (continued 1)

| Topic | agentmemory | Graphiti |
| --- | --- | --- |
| When to choose | Revisit the billing fix and its regression tests when a new agent takes over the code. | Build a graph that tracks when each plan applied and which event established that fact. |
| Deployment | [Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy) | [Python framework you run with a graph database and models Source for Graphiti Deployment](https://github.com/getzep/graphiti#graphiti-and-zep) |
| Capture | [Hooks on supported agents, explicit writes over MCP or HTTP Source for agentmemory Capture](by-subject/agentmemory-site/general/agentmemory-site-agents.md) | [Add text, messages or JSON as episodes that provide evidence for facts Source for Graphiti Capture](https://github.com/getzep/graphiti/tree/main/mcp_server) |
| Retrieval | [BM25 without a model, graph matches and optional vectors Source for agentmemory Retrieval](https://github.com/rohitg00/agentmemory#search) | [Combine semantic and keyword search with graph traversal and time filters Source for Graphiti Retrieval](https://github.com/getzep/graphiti) |
| Storage | [File-backed state by default, optional Redis Source for agentmemory Storage](https://github.com/rohitg00/agentmemory#readme) | [Your own graph store, including Neo4j, FalkorDB or Amazon Neptune Source for Graphiti Storage](https://github.com/getzep/graphiti#zep-vs-graphiti) |
| Integrations | [Agent plugins, MCP and JSON over HTTP from Python, Go, Rust or TypeScript Source for agentmemory Integrations](https://github.com/rohitg00/agentmemory#programmatic-access) | [Python library with reference MCP and REST servers Source for Graphiti Integrations](https://github.com/getzep/graphiti#reference-mcp-and-rest-servers) |

## agentmemory vsGraphiti (continued 2)

| Topic | agentmemory | Graphiti |
| --- | --- | --- |
| License | [Apache 2.0. You cover hosting and any model usage. Source for agentmemory License](https://github.com/rohitg00/agentmemory/blob/main/LICENSE) | [Apache 2.0 for the framework. Source for Graphiti License](https://github.com/getzep/graphiti/blob/main/LICENSE) |
| Get started | [Install agentmemory →](by-subject/agentmemory-site/general/agentmemory-site-index.md) | [Graphiti docs ↗](https://github.com/getzep/graphiti) |

agentmemory and Graphiti compared
