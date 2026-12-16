---
title: "agentmemory vsRedis Agent Memory"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/redis-agent-memory
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsRedis Agent Memory."
relates_to:
---

# agentmemory vsRedis Agent Memory

> Source: https://www.agent-memory.dev/vs/redis-agent-memory · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsRedis Agent Memory.

You’re migrating a chat app. The team wants old conversations to expire while keeping useful preferences for future visits.

We haven’t run Redis Agent Memory on our local test sets. [See measured comparisons](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

## agentmemory vsRedis Agent Memory (continued 1)

| Topic | agentmemory | Redis Agent Memory |
| --- | --- | --- |
| When to choose | Carry the migration plan and debugging history between the agents working on your application. | Use Redis Iris to expire old session events while keeping selected facts available across conversations. |
| Deployment | [Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy) | [Redis Cloud or self-managed Kubernetes, replacing the deprecated Agent Memory Server Source for Redis Agent Memory Deployment](https://github.com/redis/agent-memory-server) |
| Capture | [Hooks on supported agents, explicit writes over MCP or HTTP Source for agentmemory Capture](by-subject/agentmemory-site/general/agentmemory-site-agents.md) | [Extract long-term facts from session events or write them directly Source for Redis Agent Memory Capture](https://redis.io/docs/latest/develop/ai/context-engine/agent-memory/) |
| Retrieval | [BM25 without a model, graph matches and optional vectors Source for agentmemory Retrieval](https://github.com/rohitg00/agentmemory#search) | [Search by meaning and filter by owner, session, topic or namespace Source for Redis Agent Memory Retrieval](https://redis.io/docs/latest/develop/ai/context-engine/agent-memory/) |
| Storage | [File-backed state by default, optional Redis Source for agentmemory Storage](https://github.com/rohitg00/agentmemory#readme) | [Session events with optional expiry and long-term records with embeddings Source for Redis Agent Memory Storage](https://redis.io/docs/latest/develop/ai/context-engine/agent-memory/) |
| Integrations | [Agent plugins, MCP and JSON over HTTP from Python, Go, Rust or TypeScript Source for agentmemory Integrations](https://github.com/rohitg00/agentmemory#programmatic-access) | [Python and TypeScript SDKs, CLI, REST and MCP Source for Redis Agent Memory Integrations](https://redis.io/docs/latest/develop/ai/context-engine/agent-memory/) |

## agentmemory vsRedis Agent Memory (continued 2)

| Topic | agentmemory | Redis Agent Memory |
| --- | --- | --- |
| License | [Apache 2.0. You cover hosting and any model usage. Source for agentmemory License](https://github.com/rohitg00/agentmemory/blob/main/LICENSE) | [Self-managed deployments require a Redis Iris suite license. Source for Redis Agent Memory License](https://redis.io/docs/latest/operate/iris/self-managed/) |
| Get started | [Install agentmemory →](by-subject/agentmemory-site/general/agentmemory-site-index.md) | [Redis Agent Memory docs ↗](https://redis.io/docs/latest/develop/ai/context-engine/agent-memory/) |

agentmemory and Redis Agent Memory compared
