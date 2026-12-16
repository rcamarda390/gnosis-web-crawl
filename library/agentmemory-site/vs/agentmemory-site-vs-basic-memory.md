---
title: "agentmemory vsBasic Memory"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/basic-memory
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsBasic Memory."
relates_to:
---

# agentmemory vsBasic Memory

> Source: https://www.agent-memory.dev/vs/basic-memory · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsBasic Memory.

A teammate asks why you picked a queue for background jobs. Where would you look first, the session that tested it or the architecture notes?

We haven’t run Basic Memory on our local test sets. [See measured comparisons](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

## agentmemory vsBasic Memory (continued 1)

| Topic | agentmemory | Basic Memory |
| --- | --- | --- |
| When to choose | Find the commands, tests and decisions behind the queue change in the original coding session. | Keep a linked design note that you can edit in Obsidian and your agent can update through MCP. |
| Deployment | [Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy) | [Local install or a hosted workspace with optional sync Source for Basic Memory Deployment](https://github.com/basicmachines-co/basic-memory#basic-memory-cloud) |
| Capture | [Hooks on supported agents, explicit writes over MCP or HTTP Source for agentmemory Capture](by-subject/agentmemory-site/general/agentmemory-site-agents.md) | [People and agents write to the same Markdown files Source for Basic Memory Capture](https://github.com/basicmachines-co/basic-memory#why-basic-memory) |
| Retrieval | [BM25 without a model, graph matches and optional vectors Source for agentmemory Retrieval](https://github.com/rohitg00/agentmemory#search) | [Search by text or meaning and follow links between notes Source for Basic Memory Retrieval](https://github.com/basicmachines-co/basic-memory) |
| Storage | [File-backed state by default, optional Redis Source for agentmemory Storage](https://github.com/rohitg00/agentmemory#readme) | [Markdown files with a local SQLite index by default Source for Basic Memory Storage](https://github.com/basicmachines-co/basic-memory#why-basic-memory) |
| Integrations | [Agent plugins, MCP and JSON over HTTP from Python, Go, Rust or TypeScript Source for agentmemory Integrations](https://github.com/rohitg00/agentmemory#programmatic-access) | [MCP clients including Codex and Cursor, plus direct editing in Obsidian Source for Basic Memory Integrations](https://github.com/basicmachines-co/basic-memory#works-with-the-tools-you-already-use) |

## agentmemory vsBasic Memory (continued 2)

| Topic | agentmemory | Basic Memory |
| --- | --- | --- |
| License | [Apache 2.0. You cover hosting and any model usage. Source for agentmemory License](https://github.com/rohitg00/agentmemory/blob/main/LICENSE) | [AGPL 3.0 project with separate hosted plans. Source for Basic Memory License](https://github.com/basicmachines-co/basic-memory#cloud-vs-local) |
| Get started | [Install agentmemory →](by-subject/agentmemory-site/general/agentmemory-site-index.md) | [Basic Memory docs ↗](https://github.com/basicmachines-co/basic-memory) |

agentmemory and Basic Memory compared
