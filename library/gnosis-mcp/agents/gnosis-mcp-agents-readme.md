---
title: "Agents for gnosis-mcp"
category: agents
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/README.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Agents for gnosis-mcp."
relates_to:
  - by-subject/gnosis-mcp/agents/gnosis-mcp-agents-readme-2.md
---

# Agents for gnosis-mcp

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/README.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Agents for gnosis-mcp.

Subagent definitions for [Claude Code](https://code.claude.com/docs/en/sub-agents).
They live in this repo's plugin agents/ directory — the layout Claude
Code loads for a plugin (see .claude-plugin/plugin.json and
marketplace.json) — and are also plain markdown you can copy into
.claude/agents/ or ~/.claude/agents/. The goal: you shouldn't have to
write your own "how to talk to gnosis-mcp" prompt — these are the ones we
use ourselves.

## Install

See [../llms-install.md](by-subject/gnosis-mcp/general/gnosis-mcp-llms-install.md). Three paths — plugin
marketplace (one command), manual copy-paste (pick specific agents),
or MCP-server-only (no agents at all). This folder covers the
agent-specific details; install mechanics live in the single canonical
guide.

## The roster

| Agent | Model | Purpose | Pairs with skill |
|---|---|---|---|
| context-loader | haiku | Fast doc-graph primer — pulls the most-accessed docs before you start | /gnosis:context |
| doc-explorer | sonnet | Read-only navigator — search, follow the link graph, cross-reference git | /gnosis:search |
| doc-keeper | sonnet | Repairs existing docs — single-file upsert/delete, metadata and staleness fixes | /gnosis:manage |
| corpus-sync | sonnet | Bulk lifecycle — file ingest, git history, web crawl, prune, re-embed | /gnosis:ingest |
| doc-reviewer | sonnet | Pre-release audit — cross-refs docs against real code, reports drift | (produces reports, no skill pair) |
| retrieval-eval | sonnet | Retrieval metrics + regression attribution (chunk size / embedder / reranker) | /gnosis:eval, /gnosis:tune |
| deployment-check | sonnet | Verifies a deployed HTTP/REST/embeddings instance and its startup hook | (produces reports, no skill pair) |

### Which one do I spawn when?

- *"Before I start this task, remind me what we already have"* → context-loader
- *"Find me the docs about X"* → doc-explorer
- *"I added a new doc / reorganized the folder / want to index a vendor site"* → corpus-sync
- *"I need to add / delete / retag one specific file"* → doc-keeper
- *"Pre-release: are these docs accurate against current code?"* → doc-reviewer
- *"Did search get worse? Which knob did it?"* → retrieval-eval
- *"Did the deployment survive? Is /v1/embed actually up?"* → deployment-check

The three easily-confused pairs, stated as boundaries:

- doc-reviewer finds drift, doc-keeper fixes it, corpus-sync bulk-loads.
- retrieval-eval reports metrics and attributes a regression; /gnosis:tune
  runs the long sweeps.
- deployment-check verifies a running service; nobody here changes its config.

## context-loader (haiku, cheap)

Lightweight session-start agent. Runs get_context() to pull the
usage-weighted top docs for a topic, then optionally drills into the
most relevant one with get_doc. Returns a compact structured summary
under 300 words.

```
"Load context about our billing architecture"
→ get_context(topic="billing architecture")
→ summary of top 5 docs + their access counts
```

Use at the start of any task where "what do we already know about X?"
matters.

## doc-explorer (sonnet, read-only)

Search-heavy navigator. Starts with search_docs, drills with
get_doc, traverses with get_related, cross-references source code
with Read/Glob/Grep, and pulls commit history via
search_git_history when the user asks "why".

```
"How does our authentication work?"
→ search_docs("authentication")
→ get_doc(top hit)
→ get_related(that path, depth=2) for connected docs
→ Grep for the auth functions mentioned in the doc
→ structured answer with citations
```

Never writes. If the user wants a doc changed, it hands off to
doc-keeper or corpus-sync.
