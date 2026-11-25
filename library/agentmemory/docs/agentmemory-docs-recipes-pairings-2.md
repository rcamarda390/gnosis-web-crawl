---
title: "Pairings: [Graphify](https://github.com/safishamsi/graphify) — broader knowledge graph across code, docs, PDFs, images, "
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/recipes/pairings.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use Pairings: [Graphify](https://github.com/safishamsi/graphify) — broader knowledge graph across code, docs, PDFs, images, ."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-recipes-pairings.md
  - by-subject/agentmemory/docs/agentmemory-docs-recipes-pairings-3.md
---

# Pairings

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/recipes/pairings.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use Pairings: [Graphify](https://github.com/safishamsi/graphify) — broader knowledge graph across code, docs, PDFs, images, .

## [Graphify](https://github.com/safishamsi/graphify) — broader knowledge graph across code, docs, PDFs, images, videos

What it does: a single slash command (/graphify .) maps a whole project — application code, SQL schemas, R scripts, shell scripts, docs, PDFs, papers, images, videos — into one queryable knowledge graph. Output is three files: an interactive graph.html, a markdown GRAPH_REPORT.md with highlights and suggested questions, and the full graph.json. Also ships graphify export callflow-html for Mermaid call-flow architecture pages.

Runs as a skill on Claude Code, Codex, OpenCode, Cursor, Gemini CLI, Copilot CLI, VS Code Copilot Chat, Aider, OpenClaw, Factory Droid, Trae, Hermes, Kimi Code, Kiro, Pi, and Google Antigravity.

Recipe with agentmemory:

```bash
/graphify .                                     # one graph: code + docs + PDFs + images
```

This is the broadest sweep across artifacts that live alongside the code. agentmemory then captures everything the agent does while exploring that graph — the questions you asked, the conclusions, the decisions — so the next session opens with both the graph and the conversation history available.

agentmemory can also import the graph directly. With GRAPH_EXTRACTION_ENABLED=true:

```bash
curl -X POST localhost:3111/agentmemory/graph/import-graphify \
  -H 'content-type: application/json' -d '{"cwd": "'"$PWD"'"}'
```

This merges Graphify's structural entities and relationships (with their EXTRACTED/INFERRED confidence carried over as edge weight) into agentmemory's knowledge graph, so graph retrieval and context injection see codebase structure the developer never touched in a session. Re-importing after graphify update . merges instead of duplicating.

## [Graphify](https://github.com/safishamsi/graphify) — broader knowledge graph across code, docs, PDFs, images, videos (cont. 1)

The request accepts two fields: cwd (reads <cwd>/graphify-out/graph.json) or path (an explicit .json file). Both must be under ~/.agentmemory, the data directory, or a directory in AGENTMEMORY_IMPORT_ROOT; a leading ~ is expanded in all three. The import keeps the first 5000 nodes and examines the first 20000 edges. It does not use later edges to fill the edge limit. Set AGENTMEMORY_GRAPH_IMPORT_MAX_NODES and AGENTMEMORY_GRAPH_IMPORT_MAX_EDGES to raise the limits. The import writes each record in sequence inside one request, so a higher limit makes the request take longer, and a very large import can exceed the request timeout. Raise the limits in steps. When the response has truncated: true, droppedNodes and droppedEdges give what the limits left out; droppedEdges also counts examined edges with an endpoint that the node limit dropped. skippedEdges counts examined edges that are malformed or point to a node that is not in the file. When graphIndex.ready is false, the rows are stored but the viewer cannot show them yet. Follow graphIndex.action, or run agentmemory graph-index status if the response has no action.

## How the four projects line up

Four planes, four consumers, four update models. None of them try to do what the others do.

| Project | Plane | Surface | Consumer | Update model |
|---|---|---|---|---|
| [agentmemory](https://github.com/rohitg00/agentmemory) | session history (observations, decisions, preferences) | MCP + REST + hooks | agent | live (observations stream) |
| [codegraph](https://github.com/colbymchenry/codegraph) | code structure (symbols, call edges, routes) | MCP server | agent | live (FS watcher) |
| [Understand Anything](https://github.com/Lum1104/Understand-Anything) | code structure + business domain + architecture | plugin (slash commands) + web dashboard | human + agent | on-demand /understand |
| [Graphify](https://github.com/safishamsi/graphify) | code + docs + PDFs + images + videos | skill (slash command) | human + agent | on-demand /graphify |
