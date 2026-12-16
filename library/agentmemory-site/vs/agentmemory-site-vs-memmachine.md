---
title: "agentmemory vsMemMachine"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/memmachine
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsMemMachine."
relates_to:
---

# agentmemory vsMemMachine

> Source: https://www.agent-memory.dev/vs/memmachine · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsMemMachine.

A traveler usually prefers an aisle seat but requested a window for one flight. How should your app store the preference and the exception?

We haven’t run MemMachine on our local test sets. [See measured comparisons](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

| Topic | agentmemory | MemMachine |
| --- | --- | --- |
| When to choose | Find where the booking logic changed and share the relevant test run with another coding agent. | Keep a user profile and individual conversation episodes in separate stores for a travel assistant. |
| Deployment | [Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy) | [Local or Docker server, or a managed platform Source for MemMachine Deployment](https://github.com/MemMachine/MemMachine) |
| Capture | [Hooks on supported agents, explicit writes over MCP or HTTP Source for agentmemory Capture](by-subject/agentmemory-site/general/agentmemory-site-agents.md) | [Add messages and metadata per user, agent and session Source for MemMachine Capture](https://github.com/MemMachine/MemMachine) |
| Retrieval | [BM25 without a model, graph matches and optional vectors Source for agentmemory Retrieval](https://github.com/rohitg00/agentmemory#search) | [Search prior conversations and retrieve user profile facts Source for MemMachine Retrieval](https://github.com/MemMachine/MemMachine) |
| Storage | [File-backed state by default, optional Redis Source for agentmemory Storage](https://github.com/rohitg00/agentmemory#readme) | [Neo4j for episodes and SQL for profiles Source for MemMachine Storage](https://github.com/MemMachine/MemMachine) |
| Integrations | [Agent plugins, MCP and JSON over HTTP from Python, Go, Rust or TypeScript Source for agentmemory Integrations](https://github.com/rohitg00/agentmemory#programmatic-access) | [Python and TypeScript SDKs, REST API and MCP Source for MemMachine Integrations](https://github.com/MemMachine/MemMachine) |

## agentmemory vsMemMachine (continued 1)

| Topic | agentmemory | MemMachine |
| --- | --- | --- |
| License | [Apache 2.0. You cover hosting and any model usage. Source for agentmemory License](https://github.com/rohitg00/agentmemory/blob/main/LICENSE) | [Apache 2.0 for the project. Managed service available separately. Source for MemMachine License](https://github.com/MemMachine/MemMachine) |
| Get started | [Install agentmemory →](by-subject/agentmemory-site/general/agentmemory-site-index.md) | [MemMachine docs ↗](https://github.com/MemMachine/MemMachine) |

agentmemory and MemMachine compared
