---
title: "Pairings: [Graphify](https://github.com/safishamsi/graphify) — broader knowledge graph across code, docs, PDFs, images, "
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/recipes/pairings.md
last_reviewed: 2026-10-06
verified_against: "agentmemory@007a1a7 (2026-10-06)"
task: "Use Pairings: [Graphify](https://github.com/safishamsi/graphify) — broader knowledge graph across code, docs, PDFs, images, ."
relates_to: ["agentmemory-docs-recipes-pairings", "agentmemory-docs-recipes-pairings-3"]
---

# Pairings

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/recipes/pairings.md · Verified against: agentmemory@007a1a7 (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Pairings: [Graphify](https://github.com/safishamsi/graphify) — broader knowledge graph across code, docs, PDFs, images, .

## [Graphify](https://github.com/safishamsi/graphify) — broader knowledge graph across code, docs, PDFs, images, videos

What it does: a single slash command (`/graphify .`) maps a whole project — application code, SQL schemas, R scripts, shell scripts, docs, PDFs, papers, images, videos — into one queryable knowledge graph. Output is three files: an interactive `graph.html`, a markdown `GRAPH_REPORT.md` with highlights and suggested questions, and the full `graph.json`. Also ships `graphify export callflow-html` for Mermaid call-flow architecture pages.

Runs as a skill on Claude Code, Codex, OpenCode, Cursor, Gemini CLI, Copilot CLI, VS Code Copilot Chat, Aider, OpenClaw, Factory Droid, Trae, Hermes, Kimi Code, Kiro, Pi, and Google Antigravity.

Recipe with agentmemory:

```bash
/graphify .                                     # one graph: code + docs + PDFs + images
```

This is the broadest sweep across artifacts that live alongside the code. agentmemory then captures everything the agent does while exploring that graph — the questions you asked, the conclusions, the decisions — so the next session opens with both the graph and the conversation history available.

agentmemory can also import the graph directly. With `GRAPH_EXTRACTION_ENABLED=true`:

```bash
curl -X POST localhost:3111/agentmemory/graph/import-graphify \
  -H 'content-type: application/json' -d '{"cwd": "'"$PWD"'"}'
```

This merges Graphify's structural entities and relationships (with their EXTRACTED/INFERRED confidence carried over as edge weight) into agentmemory's knowledge graph, so graph retrieval and context injection see codebase structure the developer never touched in a session. Re-importing after `graphify update .` merges instead of duplicating.

## How the four projects line up

Four planes, four consumers, four update models. None of them try to do what the others do.

| Project | Plane | Surface | Consumer | Update model |
|---|---|---|---|---|
| [agentmemory](https://github.com/rohitg00/agentmemory) | session history (observations, decisions, preferences) | MCP + REST + hooks | agent | live (observations stream) |
| [codegraph](https://github.com/colbymchenry/codegraph) | code structure (symbols, call edges, routes) | MCP server | agent | live (FS watcher) |
| [Understand Anything](https://github.com/Lum1104/Understand-Anything) | code structure + business domain + architecture | plugin (slash commands) + web dashboard | **human** + agent | on-demand `/understand` |
| [Graphify](https://github.com/safishamsi/graphify) | code + docs + PDFs + images + videos | skill (slash command) | human + agent | on-demand `/graphify` |

## Question types each project handles best

| Question shape | Best tool |
|---|---|
| "What's the architecture of this repo?" | Understand-Anything dashboard or Graphify `graph.html` |
| "Where is symbol X defined? Who calls it?" | codegraph (`codegraph_node`, `codegraph_callers`) |
| "What does this PDF spec say about the rate limit?" | Graphify |
| "Why did we pick X over Y three sessions ago?" | agentmemory (`memory_smart_search`) |
| "What did we ship on April 8?" | agentmemory (`memory_timeline`) |
| "How does the payment flow work in this codebase?" | Understand-Anything (`/understand-chat`) |
| "Trace impact of changing `Foo::bar`" | codegraph (`codegraph_impact`) or Understand-Anything (`/understand-diff`) |
| "What preferences has the team locked in?" | agentmemory |
