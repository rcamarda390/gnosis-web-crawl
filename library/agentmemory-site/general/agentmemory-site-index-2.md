---
title: "persistent memory   across your agents.: A trail of observations"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use persistent memory   across your agents.: A trail of observations."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-index.md
  - by-subject/agentmemory-site/general/agentmemory-site-index-3.md
---

# persistent memory   across your agents.

> Source: https://www.agent-memory.dev/ · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use persistent memory   across your agents.: A trail of observations.

## A trail of observations

AgentMemory stores the prompt, files and a bounded copy of the tool output. Each observation links back to the session that produced it.

Local storeMonday · 14:03

obs\_01Login fails after about 15 minutes.

obs\_02Read src/auth/session.ts

obs\_032 auth tests failed

obs\_04Changed src/auth/refresh.ts

obs\_0541 auth tests passed

## How the fix becomes searchable

Keyword search can match the exact filename. With embeddings enabled, semantic search can also connect a phrase like “signed out too soon” to a session timeout.

Search indexMonday · 14:03

loginobs\_01

sessionobs\_02

authobs\_02 · obs\_03 · obs\_04 · obs\_05

refreshobs\_04

passedobs\_05

## One memory, four sources

With a model provider configured, AgentMemory can summarize related observations into a memory. The original events stay linked so you can check the summary.

Saved memoryMonday · 14:08

Projectatlas-web

MemorySession tokens expire after 15 minutes. Refresh runs in src/auth/refresh.ts. Verify with npm test -- auth.

Sourcesobs\_02 · obs\_03 · obs\_04 · obs\_05

## A different agent picks up the fix

On Tuesday, a new session needs the same code. The agent gets the project memory in context, including the file to open and the command to check its work.

New sessionTuesday · 09:41

PromptAdd a “remember me” option to login.

ContextSession tokens expire after 15 minutes. Refresh runs in src/auth/refresh.ts. Verify with npm test -- auth.

Readsrc/auth/refresh.ts

Testnpm test -- auth

Step 1 of 5

What it keeps

## What carries over to the next session?

1. 01

### Observations

Capture hooks record prompts, tool calls and a limited amount of each result.

with capture enabled

2. 02

### Memories and lessons

Save a project decision directly, or use a model to summarize related observations with links to their sources.

model optional

3. 03

### Knowledge graph

Entities and the links between them, for questions that span many sessions.

optional

Benchmarks

## How much can your agent recall?

On LoCoMo, AgentMemory found every required conversation turn for 1,111 of 1,531 questions. That’s 30 more than Mem0 at the same token limit.

[Compare tools](by-subject/agentmemory-site/general/agentmemory-site-vs.md) [All 8 benchmarks](by-subject/agentmemory-site/general/agentmemory-site-benchmarks.md)

[82% HotpotQA · 200 tokens Complete evidence for 369 of 450 questions. Compare local models and API costs.](by-subject/agentmemory-site/general/agentmemory-site-benchmarks.md)

| Tool | [LoCoMo](by-subject/agentmemory-site/general/agentmemory-site-vs.md) | [HotpotQA](by-subject/agentmemory-site/general/agentmemory-site-vs.md) |
| --- | --- | --- |
| AgentMemory | 72.57% | 97.50% |
| Mem0 | 70.61% | 96.00% |
| LangGraph | 68.91% | 94.00% |
| Supermemory | 67.60% | 91.00% |
| Hindsight | 62.18% | 94.00% |

Local evidence coverage · 1,200 tokens

We selected two runs. On LoCoMo, AgentMemory used hybrid search and each tool kept its own ranking. On 200 HotpotQA questions, AgentMemory used lexical search and we applied experimental BGE reranking to every tool.

Compare search methods on ATM-Bench

| Question type | Scoped BM25 | Local hybrid |
| --- | --- | --- |
| [All↗](by-subject/agentmemory-site/general/agentmemory-site-benchmarks.md) | 69.39% | 70.95% |
| [List↗](by-subject/agentmemory-site/general/agentmemory-site-benchmarks.md) | 44.68% | 57.00% |
| [Number↗](by-subject/agentmemory-site/general/agentmemory-site-benchmarks.md) | 74.00% | 75.37% |
| [Open-ended↗](by-subject/agentmemory-site/general/agentmemory-site-benchmarks.md) | 72.85% | 71.62% |

ATM-Bench · Recall@10 · Local development builds

Local and self-hosted

## How agents share memory

Connect Claude Code and Codex to one local server. Save a fix in either agent and search for it in the other. Keyword search needs no model key.

[Connect your agents](by-subject/agentmemory-site/general/agentmemory-site-agents.md)

Claude Code Local disk Codex

Codex reuses the original job ID to avoid duplicate exports.

Install
