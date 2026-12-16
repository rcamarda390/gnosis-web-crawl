---
title: "AgentMemory: Capture, store, recall"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/index.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use AgentMemory: Capture, store, recall."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-docs.md
  - by-subject/agentmemory-site/general/agentmemory-site-docs-2.md
---

# AgentMemory

> Source: https://www.agent-memory.dev/docs/index.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use AgentMemory: Capture, store, recall.

## Capture, store, recall

Hooks and plugins capture each session as observations. Your agent saves decisions and lessons on purpose. In the next session, the agent searches that memory with MCP tools or the REST API, and hooks can inject it at session start when you turn that on. See [How it works](by-subject/agentmemory-site/docs/agentmemory-site-docs-how-it-works.md) and [Memory types](by-subject/agentmemory-site/docs/agentmemory-site-docs-memory-types.md).

Hooks, MCP tools, and the REST API write observations, memories, lessons, and crystals to a local server on port 3111. The next session searches them with memory\_recall and memory\_smart\_search, can receive them as session-start context when AGENTMEMORY\_INJECT\_CONTEXT is true, and shows them in the viewer on port 3113.

What to keep

## What should your agent remember?

> [card] [Memories](by-subject/agentmemory-site/docs/agentmemory-site-docs-memory-types.md)
>
> A decision or fact, such as why the payments API requires idempotency keys.

> [card] [Lessons](by-subject/agentmemory-site/docs/agentmemory-site-docs-memory-types.md)
>
> A rule learned from a mistake, such as running the migration check before a schema change.

> [card] [Observations](by-subject/agentmemory-site/docs/agentmemory-site-docs-memory-types.md)
>
> What happened in a session, such as the tool call that explained a failing test.

> [card] [Crystals](by-subject/agentmemory-site/docs/agentmemory-site-docs-crystals-and-replay.md)
>
> A compact record of finished work, kept after raw events are pruned.

Saving, session capture, and keyword recall work without an LLM or embedding provider. Add [embeddings](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md) for semantic search and an [LLM provider](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md) for summaries and consolidation. Data leaves the machine only when you turn on a remote model provider or sharing. Read [Security](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md) before you allow remote access.

Reference

## Look something up

> [card] [CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-cli.md)
>
> Every command and flag of the agentmemory CLI.

> [card] [MCP tools](by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools.md)
>
> The 54 tools your agent can call, grouped by task.

> [card] [API reference](by-subject/agentmemory-site/docs/agentmemory-site-docs-rest-api.md)
>
> Routes, authentication, and request rules for port 3111.

> [card] [Troubleshooting](by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting.md)
>
> Fixes for startup, connection, capture, and recall problems.
