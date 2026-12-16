---
title: "agentmemory vsLetta"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/letta
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsLetta."
relates_to:
---

# agentmemory vsLetta

> Source: https://www.agent-memory.dev/vs/letta · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsLetta.

A nightly job has to pick up where your laptop stopped. Should another agent retrieve your work, or should the same agent continue on a new machine?

We haven’t run Letta on our local test sets. [See measured comparisons](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

## agentmemory vsLetta (continued 1)

| Topic | agentmemory | Letta |
| --- | --- | --- |
| When to choose | Keep your current agents and connect a scheduled worker to their project history over HTTP. | Run a stateful agent whose identity, memory files and conversations move between machines. |
| Deployment | [Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy) | [Local backend, Letta Cloud or a self-hosted runtime Source for Letta Deployment](https://docs.letta.com/) |
| Capture | [Hooks on supported agents, explicit writes over MCP or HTTP Source for agentmemory Capture](by-subject/agentmemory-site/general/agentmemory-site-agents.md) | [Agents edit their own memory files as they work Source for Letta Capture](https://docs.letta.com/concepts/memfs) |
| Retrieval | [BM25 without a model, graph matches and optional vectors Source for agentmemory Retrieval](https://github.com/rohitg00/agentmemory#search) | [Search memory files or keep selected context in the prompt Source for Letta Retrieval](https://docs.letta.com/concepts/memfs) |
| Storage | [File-backed state by default, optional Redis Source for agentmemory Storage](https://github.com/rohitg00/agentmemory#readme) | [Git-backed MemFS for agent memory and shared files Source for Letta Storage](https://docs.letta.com/concepts/memfs) |
| Integrations | [Agent plugins, MCP and JSON over HTTP from Python, Go, Rust or TypeScript Source for agentmemory Integrations](https://github.com/rohitg00/agentmemory#programmatic-access) | [Letta Code CLI, Agent SDK, MCP and scheduled tasks Source for Letta Integrations](https://docs.letta.com/) |
| License | [Apache 2.0. You cover hosting and any model usage. Source for agentmemory License](https://github.com/rohitg00/agentmemory/blob/main/LICENSE) | [Apache 2.0 Letta Code harness. Cloud services are separate. Source for Letta License](https://github.com/letta-ai/letta-code) |

## agentmemory vsLetta (continued 2)

| Topic | agentmemory | Letta |
| --- | --- | --- |
| Get started | [Install agentmemory →](by-subject/agentmemory-site/general/agentmemory-site-index.md) | [Letta docs ↗](https://docs.letta.com/) |

agentmemory and Letta compared
