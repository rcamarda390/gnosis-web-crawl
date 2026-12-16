---
title: "agentmemory vsLangGraph Store: Local configurations (cont. 1)"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/langgraph
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsLangGraph Store: Local configurations (cont. 1)."
relates_to:
  - by-subject/agentmemory-site/vs/agentmemory-site-vs-langgraph.md
---

# agentmemory vsLangGraph Store

> Source: https://www.agent-memory.dev/vs/langgraph · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsLangGraph Store: Local configurations (cont. 1).

## Local configurations (cont. 1)

| Topic | agentmemory | LangGraph Store |
| --- | --- | --- |
| When to choose | Carry the implementation history across coding tools without building a graph workflow. | Define the keys and namespaces your LangGraph nodes use to share data across threads. |
| Deployment | [Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy) | [Library in your application with a storage backend you choose Source for LangGraph Store Deployment](https://docs.langchain.com/oss/python/langgraph/stores) |
| Capture | [Hooks on supported agents, explicit writes over MCP or HTTP Source for agentmemory Capture](by-subject/agentmemory-site/general/agentmemory-site-agents.md) | [Write a value under a key and namespace from application code Source for LangGraph Store Capture](https://docs.langchain.com/oss/python/langgraph/stores) |
| Retrieval | [BM25 without a model, graph matches and optional vectors Source for agentmemory Retrieval](https://github.com/rohitg00/agentmemory#search) | [Search a namespace with optional embedding-based similarity Source for LangGraph Store Retrieval](https://docs.langchain.com/oss/python/langgraph/stores) |
| Storage | [File-backed state by default, optional Redis Source for agentmemory Storage](https://github.com/rohitg00/agentmemory#readme) | [In memory for testing or persistent stores such as PostgreSQL, MongoDB and Redis Source for LangGraph Store Storage](https://docs.langchain.com/oss/python/langgraph/stores) |
| Integrations | [Agent plugins, MCP and JSON over HTTP from Python, Go, Rust or TypeScript Source for agentmemory Integrations](https://github.com/rohitg00/agentmemory#programmatic-access) | [LangGraph nodes can share a store across conversation threads Source for LangGraph Store Integrations](https://docs.langchain.com/oss/python/langgraph/stores) |

## Local configurations (cont. 2)

| Topic | agentmemory | LangGraph Store |
| --- | --- | --- |
| License | [Apache 2.0. You cover hosting and any model usage. Source for agentmemory License](https://github.com/rohitg00/agentmemory/blob/main/LICENSE) | [MIT license for the LangGraph library. Source for LangGraph Store License](https://github.com/langchain-ai/langgraph/blob/main/LICENSE) |
| Get started | [Install agentmemory →](by-subject/agentmemory-site/general/agentmemory-site-index.md) | [LangGraph Store docs ↗](https://docs.langchain.com/oss/python/langgraph/stores) |

agentmemory and LangGraph Store compared
