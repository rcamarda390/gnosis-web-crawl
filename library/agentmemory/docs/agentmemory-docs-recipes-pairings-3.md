---
title: "Pairings: How the four projects line up"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/recipes/pairings.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Pairings: How the four projects line up."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-recipes-pairings.md
  - by-subject/agentmemory/docs/agentmemory-docs-recipes-pairings-2.md
---

# Pairings

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/recipes/pairings.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Pairings: How the four projects line up.

## How the four projects line up

Four planes, four consumers, four update models. None of them try to do what the others do.

| Project | Plane | Surface | Consumer | Update model |
|---|---|---|---|---|
| [agentmemory](https://github.com/rohitg00/agentmemory) | session history (observations, decisions, preferences) | MCP + REST + hooks | agent | live (observations stream) |
| [codegraph](https://github.com/colbymchenry/codegraph) | code structure (symbols, call edges, routes) | MCP server | agent | live (FS watcher) |
| [Understand Anything](https://github.com/Lum1104/Understand-Anything) | code structure + business domain + architecture | plugin (slash commands) + web dashboard | human + agent | on-demand /understand |
| [Graphify](https://github.com/Graphify-Labs/graphify) | code + docs + PDFs + images + videos | skill (slash command) | human + agent | on-demand /graphify |

## Question types each project handles best

| Question shape | Best tool |
|---|---|
| "What's the architecture of this repo?" | Understand-Anything dashboard or Graphify graph.html |
| "Where is symbol X defined? Who calls it?" | codegraph (codegraph_node, codegraph_callers) |
| "What does this PDF spec say about the rate limit?" | Graphify |
| "Why did we pick X over Y three sessions ago?" | agentmemory (memory_smart_search) |
| "What did we ship on April 8?" | agentmemory (memory_timeline) |
| "How does the payment flow work in this codebase?" | Understand-Anything (/understand-chat) |
| "Trace impact of changing Foo::bar" | codegraph (codegraph_impact) or Understand-Anything (/understand-diff) |
| "What preferences has the team locked in?" | agentmemory |

## Suggested install order for a brand-new project

1. agentmemory — observe and persist from day one, even before the codebase has structure. Run npx @agentmemory/agentmemory connect and pick your agent.
2. codegraph — once code lands, agent queries answer from the index instead of grepping. Run npx @colbymchenry/codegraph.
3. Understand Anything *or* Graphify — when the codebase passes a few thousand LOC or starts shipping docs and PDFs alongside code, generate the graph for visual exploration and onboarding. Run /plugin install understand-anything or uv tool install graphifyy && graphify install.

All four are local-first (no data leaves the machine for code-graph workloads). Stacking them costs nothing extra at the network boundary.

## Cross-project benchmark idea

eval/runner/adapters/ accepts new adapters against the same coding-agent-life-v1 corpus and the published LongMemEval _s benchmark. A codegraph adapter or an understand-anything adapter or a graphify adapter would let us publish a side-by-side scorecard showing which project owns which question class. The win for the ecosystem is precise framing: each project gets credit for what it does best, with reproducible numbers from a shared harness.

If you build any of those adapters, open a PR against agentmemory with the adapter file under eval/runner/adapters/ and a scorecard under docs/benchmarks/. The scaffold and contract live in [eval/README.md](https://github.com/rohitg00/agentmemory/blob/v0.9.36/eval/README.md).
