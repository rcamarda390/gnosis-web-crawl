---
title: "agentmemory vsLongMemory"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/longmemory
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsLongMemory."
relates_to:
---

# agentmemory vsLongMemory

> Source: https://www.agent-memory.dev/vs/longmemory · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsLongMemory.

A support ticket mentions an endpoint you retired last month. Which version of the configuration matters?

We haven’t run LongMemory on our local test sets. [See measured comparisons](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

## agentmemory vsLongMemory (continued 1)

| Topic | agentmemory | LongMemory |
| --- | --- | --- |
| When to choose | Find the coding session that removed the endpoint and the commands that verified its replacement. | Ask which endpoint was valid on the day of the ticket, even after a later update replaced it. |
| Deployment | [Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy) | [TypeScript library or self-hosted service with Docker support Source for LongMemory Deployment](https://github.com/CaviraOSS/LongMemory) |
| Capture | [Hooks on supported agents, explicit writes over MCP or HTTP Source for agentmemory Capture](by-subject/agentmemory-site/general/agentmemory-site-agents.md) | [Ingest text under a user ID through the library or service Source for LongMemory Capture](https://github.com/CaviraOSS/LongMemory#1-use-it-in-10-seconds) |
| Retrieval | [BM25 without a model, graph matches and optional vectors Source for agentmemory Retrieval](https://github.com/rohitg00/agentmemory#search) | [Choose strict, historical or associative recall for each query Source for LongMemory Retrieval](https://github.com/CaviraOSS/LongMemory#4-recall-modes) |
| Storage | [File-backed state by default, optional Redis Source for agentmemory Storage](https://github.com/rohitg00/agentmemory#readme) | [In memory or in a persistent SQLite file Source for LongMemory Storage](https://github.com/CaviraOSS/LongMemory#persist-with-sqlite) |
| Integrations | [Agent plugins, MCP and JSON over HTTP from Python, Go, Rust or TypeScript Source for agentmemory Integrations](https://github.com/rohitg00/agentmemory#programmatic-access) | [TypeScript, Python HTTP client, CLI, MCP and VS Code Source for LongMemory Integrations](https://github.com/CaviraOSS/LongMemory) |

## agentmemory vsLongMemory (continued 2)

| Topic | agentmemory | LongMemory |
| --- | --- | --- |
| License | [Apache 2.0. You cover hosting and any model usage. Source for agentmemory License](https://github.com/rohitg00/agentmemory/blob/main/LICENSE) | [Apache 2.0 project. Source for LongMemory License](https://github.com/CaviraOSS/LongMemory/blob/main/LICENSE) |
| Get started | [Install agentmemory →](by-subject/agentmemory-site/general/agentmemory-site-index.md) | [LongMemory docs ↗](https://github.com/CaviraOSS/LongMemory) |

agentmemory and LongMemory compared
