---
title: "Inside AgentMemory"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/how-it-works
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Inside AgentMemory."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-how-it-works-2.md
---

# Inside AgentMemory

> Source: https://www.agent-memory.dev/how-it-works · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Inside AgentMemory.

With capture enabled, AgentMemory saves prompts, tool calls and a bounded copy of their output. Your next session can retrieve the parts relevant to its task.

[Recall](by-subject/agentmemory-site/general/agentmemory-site-how-it-works.md) [Performance](by-subject/agentmemory-site/general/agentmemory-site-how-it-works.md) [Research](by-subject/agentmemory-site/general/agentmemory-site-how-it-works.md)

## Run it locally

1. Run setup with Node.js 20 or newer. Choose the global CLI for the commands below.

2. Connect Claude Code over MCP and install capture hooks.

3. Check server health, memory count and active providers.

4. Find configuration problems and suggested fixes.

5. Optional. Add sample sessions and test recall. The demo stops any server it starts.

## What starts on your machine

iii engine127.0.0.1:49134Runs the workers. Setup verifies the engine checksum.

State workerFile storageKeeps memories in the local data directory by default.

HTTP worker:3111Serves the REST API. Setup creates a bearer secret on first start.

AgentMemory workerViewer :3113Handles capture, search and the knowledge graph.

Use --instance 1 to run a second Worker Compose project with its own data and ports.

- ### API keys

  Capture, keyword search and graph search work locally without a key. Model providers are optional.

- ### Background service

  Follow the [deployment guide](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md) to keep the server running with systemd, launchd or Docker Compose.

- ### Removal

  Run agentmemory stop first. Then use agentmemory remove --keep-data to disconnect agents and keep your memories.

Recall

## What fits in the next session?

A search finds 10 matches across 195 records. Adjust the budget to see which previews reach the agent, in order of relevance.

Example task

### Fix the white flash when dark mode loads.

Recall budget512 tokens

128 more tokens to fit the next preview.

History195 records

4 included6 over budget185 unrelated

Next session512 / 512 tokens

Select a row to fit every preview through that rank.

Illustrative token estimates for previews from Claude Code, Grok Build and Codex. The full records stay in memory.

- ScopeFilter by project and agent, then choose saved memories or tool activity. [recall guide](https://github.com/rohitg00/agentmemory/blob/main/docs/recall.md)
- BudgetSet a token budget for result previews. The estimate excludes response metadata. [context budgets](https://github.com/rohitg00/agentmemory/blob/main/docs/recall.md#budgeted-recall)
- SourcesUse a result ID to retrieve the full record behind a shortened preview. [source expansion](https://github.com/rohitg00/agentmemory/blob/main/docs/recall.md#recover-full-content)

Performance
