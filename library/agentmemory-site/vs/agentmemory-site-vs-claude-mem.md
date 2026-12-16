---
title: "agentmemory vsclaude-mem"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/claude-mem
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsclaude-mem."
relates_to:
---

# agentmemory vsclaude-mem

> Source: https://www.agent-memory.dev/vs/claude-mem · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsclaude-mem.

You reopen a repository after a week away. How much processing should happen between a tool call and the summary in your next session?

We haven’t run claude-mem on our local test sets. [See measured comparisons](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

| Topic | agentmemory | claude-mem |
| --- | --- | --- |
| When to choose | Start with searchable captures without an LLM, then enable model features as you need them. | Run an observer alongside your agent to condense observations and prepare the next session. |
| Deployment | [Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy) | [Local worker with a choice of observer providers Source for claude-mem Deployment](https://github.com/thedotmack/claude-mem) |
| Capture | [Hooks on supported agents, explicit writes over MCP or HTTP Source for agentmemory Capture](by-subject/agentmemory-site/general/agentmemory-site-agents.md) | [Lifecycle hooks record tool use and prepare a session summary Source for claude-mem Capture](https://docs.claude-mem.ai/introduction) |
| Retrieval | [BM25 without a model, graph matches and optional vectors Source for agentmemory Retrieval](https://github.com/rohitg00/agentmemory#search) | [Full-text search with an optional semantic index Source for claude-mem Retrieval](https://docs.claude-mem.ai/introduction) |
| Storage | [File-backed state by default, optional Redis Source for agentmemory Storage](https://github.com/rohitg00/agentmemory#readme) | [SQLite for sessions and observations, optional Chroma index Source for claude-mem Storage](https://docs.claude-mem.ai/introduction) |
| Integrations | [Agent plugins, MCP and JSON over HTTP from Python, Go, Rust or TypeScript Source for agentmemory Integrations](https://github.com/rohitg00/agentmemory#programmatic-access) | [Coding agent installer, hooks and MCP search tools Source for claude-mem Integrations](https://github.com/thedotmack/claude-mem) |

## agentmemory vsclaude-mem (continued 1)

| Topic | agentmemory | claude-mem |
| --- | --- | --- |
| License | [Apache 2.0. You cover hosting and any model usage. Source for agentmemory License](https://github.com/rohitg00/agentmemory/blob/main/LICENSE) | [Apache 2.0 project. Observer provider costs vary. Source for claude-mem License](https://github.com/thedotmack/claude-mem) |
| Get started | [Install agentmemory →](by-subject/agentmemory-site/general/agentmemory-site-index.md) | [claude-mem docs ↗](https://docs.claude-mem.ai/introduction) |

agentmemory and claude-mem compared
