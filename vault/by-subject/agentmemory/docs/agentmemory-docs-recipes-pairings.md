---
title: "Pairings"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/recipes/pairings.md
last_reviewed: 2026-10-06
verified_against: "agentmemory@007a1a7 (2026-10-06)"
task: "Use Pairings."
relates_to: ["agentmemory-docs-recipes-pairings-2"]
---

# Pairings

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/recipes/pairings.md · Verified against: agentmemory@007a1a7 (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Pairings.

Open-source projects shipping the rest of the AI coding agent context layer. agentmemory ships persistent session memory. The projects below ship code-graph indexing, multi-agent build pipelines with dashboards, and broader knowledge graphs across non-code assets. Stack them and your agent gets a fuller picture in fewer tool calls.

## [codegraph](https://github.com/colbymchenry/codegraph) — pre-indexed code knowledge graph (MCP)

What it does: builds a SQLite-backed code knowledge graph (symbols, call edges, route handlers, full-text search) and exposes it through an MCP server with 8 tools (`codegraph_search`, `codegraph_context`, `codegraph_callers`, `codegraph_callees`, `codegraph_impact`, `codegraph_node`, `codegraph_status`, `codegraph_files`). File watcher keeps the index fresh. Their published benchmark (across VS Code, Django, Tokio, OkHttp, Gin, Alamofire, Excalidraw) shows agents finishing the same architecture question in **~35% less cost, ~70% fewer tool calls** when codegraph is wired in.

Recipe with agentmemory — both as MCP servers on the same agent:

```jsonc
// ~/.claude.json or your agent's MCP config
{
  "mcpServers": {
    "codegraph": {
      "type": "stdio",
      "command": "codegraph",
      "args": ["serve", "--mcp"]
    },
    "agentmemory": {
      "type": "stdio",
      "command": "npx",
      "args": ["@agentmemory/mcp"]
    }
  }
}
```

Question routing that falls out:

| Question | Tool the agent reaches for |
|---|---|
| "What does `shipctl helm install` call?" | `codegraph_callees` |
| "Where is `auth_check` defined?" | `codegraph_node` |
| "Which routes hit the user controller?" | `codegraph_callers` on the controller node |
| "What did we decide last week about retries?" | `memory_smart_search` |
| "Why did we pick async-std?" | `memory_recall` |
| "Fix the auth bug from the post-mortem" | `memory_smart_search` → post-mortem session, then `codegraph_node` → current `auth.rs` |

## [Understand Anything](https://github.com/Lum1104/Understand-Anything) — multi-agent code-graph pipeline + dashboard

What it does: a Claude Code plugin (also installable on 13+ other agents) runs a multi-agent pipeline over a project and produces an interactive web dashboard at `understand-anything.com`. Architecture layers, business-flow domain view, guided tours, persona-adaptive UI, diff impact analysis, framework-aware routes across 14 frameworks. The graph commits to `.understand-anything/knowledge-graph.json` so teammates skip the pipeline.

Slash commands:
- `/understand` — build the graph (incremental on re-run)
- `/understand-dashboard` — open the interactive web dashboard
- `/understand-chat` — ask anything about the codebase
- `/understand-diff` — analyze impact of current changes
- `/understand-explain` — deep-dive a file or function
- `/understand-onboard` — generate an onboarding guide
- `/understand-domain` — extract business domains, flows, steps
- `/understand-knowledge` — analyze an LLM wiki knowledge base

Recipe with agentmemory:

```bash
# Day 1 — new team member joins
/understand                                     # builds the graph
/understand-dashboard                           # opens the visual map
/understand-onboard                             # generates onboarding guide

# Week 2 — same engineer hits a bug
/understand-explain src/auth.rs                 # architecture context
# agentmemory MCP surfaces the post-mortem and the past 3 fixes touching auth.rs
```

The graph teaches you the codebase. agentmemory remembers what you and the agent already did inside it. The two planes don't overlap.
