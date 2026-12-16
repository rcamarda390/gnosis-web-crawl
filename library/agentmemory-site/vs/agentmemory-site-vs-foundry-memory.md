---
title: "agentmemory vsMicrosoft Foundry Memory"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/foundry-memory
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsMicrosoft Foundry Memory."
relates_to:
---

# agentmemory vsMicrosoft Foundry Memory

> Source: https://www.agent-memory.dev/vs/foundry-memory · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsMicrosoft Foundry Memory.

A user asks a reporting bot to remember their preferred date format. The engineering team also needs a record of the change to the export code.

We haven’t run Microsoft Foundry Memory on our local test sets. [See measured comparisons](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

| Topic | agentmemory | Microsoft Foundry Memory |
| --- | --- | --- |
| When to choose | Trace the export change back to the coding session that produced it. | Attach a memory store to a Foundry agent and let users update their saved preferences. |
| Deployment | [Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy) | [Managed feature of Microsoft Foundry Agent Service in preview Source for Microsoft Foundry Memory Deployment](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-memory) |
| Capture | [Hooks on supported agents, explicit writes over MCP or HTTP Source for agentmemory Capture](by-subject/agentmemory-site/general/agentmemory-site-agents.md) | [Extract details from conversations or accept requests to remember and forget Source for Microsoft Foundry Memory Capture](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-memory) |
| Retrieval | [BM25 without a model, graph matches and optional vectors Source for agentmemory Retrieval](https://github.com/rohitg00/agentmemory#search) | [Search for relevant memories through an agent tool or the store API Source for Microsoft Foundry Memory Retrieval](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-memory) |
| Storage | [File-backed state by default, optional Redis Source for agentmemory Storage](https://github.com/rohitg00/agentmemory#readme) | [Managed memory items with store-level expiration settings Source for Microsoft Foundry Memory Storage](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-memory) |

## agentmemory vsMicrosoft Foundry Memory (continued 1)

| Topic | agentmemory | Microsoft Foundry Memory |
| --- | --- | --- |
| Integrations | [Agent plugins, MCP and JSON over HTTP from Python, Go, Rust or TypeScript Source for agentmemory Integrations](https://github.com/rohitg00/agentmemory#programmatic-access) | [REST API and SDKs for Python, C#, JavaScript and Java Source for Microsoft Foundry Memory Integrations](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/memory-usage) |
| License | [Apache 2.0. You cover hosting and any model usage. Source for agentmemory License](https://github.com/rohitg00/agentmemory/blob/main/LICENSE) | [Azure subscription and preview terms apply. Source for Microsoft Foundry Memory License](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-memory) |
| Get started | [Install agentmemory →](by-subject/agentmemory-site/general/agentmemory-site-index.md) | [Microsoft Foundry Memory docs ↗](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-memory) |

agentmemory and Microsoft Foundry Memory compared
