---
title: "MCP tools: Lessons and insights"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/mcp-tools.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use MCP tools: Lessons and insights."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools-3.md
---

# MCP tools

> Source: https://www.agent-memory.dev/docs/mcp-tools.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP tools: Lessons and insights.

## Lessons and insights

| Tool | Description |
| - | - |
| memory\_lesson\_save | Save a lesson learned from this session. Lessons have confidence scores that strengthen when reinforced and decay when not used. Duplicate content auto-strengthens the existing lesson. Pass sourceIds (up to 50 session, memory, observation, or crystal ids) to record where the lesson came from. |
| memory\_lesson\_recall | Search lessons by query. Returns lessons sorted by confidence and recency. Use to check what the agent has learned before making decisions. |
| memory\_lesson\_delete | Soft-delete a lesson by id. Deleted lessons are excluded from recall and list; re-saving the same content creates a fresh lesson. |
| memory\_reflect | Traverse the knowledge graph, group related memories by concept clusters, and synthesize higher-order insights via LLM. Returns new and reinforced insights. |
| memory\_insight\_list | List synthesized insights: higher-order observations derived from patterns across memories, lessons, and crystals. |

## Actions and coordination

| Tool | Description |
| - | - |
| memory\_action\_create | Create an actionable work item with typed dependencies. Actions track what agents need to do and how work items relate to each other. |
| memory\_action\_update | Update an action's status, priority, or details. Set status to 'done' to complete it and unblock dependent actions. |
| memory\_frontier | Get all unblocked actions ranked by priority and urgency. Returns the frontier of actionable work with no unsatisfied dependencies. |
| memory\_next | Get the single most important next action to work on. Combines dependency resolution, priority, and recency into a score. |
| memory\_lease | Acquire, release, or renew an exclusive lease on an action. Prevents multiple agents from working on the same thing. |
| memory\_routine\_run | Instantiate a frozen workflow routine, creating actions for each step with proper dependencies. |
| memory\_signal\_send | Send a message to another agent or broadcast. Supports threading, typed messages, and TTL expiration. |
| memory\_signal\_read | Read messages for an agent. Marks delivered messages as read. |
| memory\_checkpoint | Create or resolve an external checkpoint (CI result, approval, deploy status) that gates action progress. |
| memory\_sentinel\_create | Create an event-driven sentinel that watches for conditions (webhook, timer, threshold, pattern, approval) and auto-unblocks gated actions when triggered. |
| memory\_sentinel\_trigger | Externally fire a sentinel, providing an optional result payload. Unblocks any gated actions. |
| memory\_sketch\_create | Create an ephemeral action graph for exploratory work. Auto-expires after TTL. Can be promoted to permanent actions or discarded. |
| memory\_sketch\_promote | Promote a sketch's ephemeral actions to permanent actions. Makes the exploratory work official. |
| memory\_facet\_tag | Attach a structured tag (dimension:value) to an action, memory, or observation for multi-dimensional categorization. |

## Actions and coordination (cont. 1)

| Tool | Description |
| - | - |
| memory\_facet\_query | Query targets by facet tags with AND/OR logic. Find all actions tagged priority:urgent AND team:backend. |

## Crystals and export

| Tool | Description |
| - | - |
| memory\_crystallize | Compress completed action chains into compact crystal digests using LLM summarization. Extracts narrative, key outcomes, files affected, and lessons. |
| memory\_export | Export all memory data as JSON. |
| memory\_obsidian\_export | Export memories, lessons, and crystals as Obsidian-compatible Markdown files with YAML frontmatter and wikilinks for graph view. |
| memory\_claude\_bridge\_sync | Sync memory state to/from Claude Code's native MEMORY.md file. |
| memory\_snapshot\_create | Create a git-versioned snapshot of current memory state. |

## Graph

| Tool | Description |
| - | - |
| memory\_graph\_query | Query the knowledge graph for entities and relationships. |
| memory\_relations | Query the memory relationship graph. |
