---
title: "Agents for gnosis-mcp: Pair skills"
category: agents
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/README.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Agents for gnosis-mcp: Pair skills."
relates_to:
  - by-subject/gnosis-mcp/agents/gnosis-mcp-agents-readme.md
  - by-subject/gnosis-mcp/agents/gnosis-mcp-agents-readme-3.md
---

# Agents for gnosis-mcp

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/README.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Agents for gnosis-mcp: Pair skills.

## Pair skills

The skills/ folder has companion slash commands — one per common
workflow. They're designed to call the same MCP tools but with
structured CLI-style args:

| Skill | What it does |
|---|---|
| /gnosis:setup | First-time wizard: install → init-db → ingest → wire your editor |
| /gnosis:ingest | Bulk ingest (files, git, crawl) + re-ingest + prune |
| /gnosis:eval | Run the retrieval harness, interpret the metrics, diff the baseline |
| /gnosis:tune | Chunk-size sweep against your own golden query set |
| /gnosis:search | Keyword / hybrid / git-history search with formatted output |
| /gnosis:manage | Single-file CRUD (add, delete, update metadata, related) |
| /gnosis:context | Usage-weighted topic primer |
| /gnosis:status | Connectivity, schema, corpus health |

Copy both agents/ and skills/ — they work better together. Agents
own the reasoning; skills own the boilerplate.

## Minimal .mcp.json

Stdio transport (simplest, one server per editor session):

```json
{
  "mcpServers": {
    "gnosis": {
      "command": "gnosis-mcp",
      "args": ["serve"]
    }
  }
}
```

Streamable-HTTP (shared server, multiple editors/sessions):

```json
{
  "mcpServers": {
    "gnosis": {
      "type": "url",
      "url": "http://127.0.0.1:8000/mcp"
    }
  }
}
```

Start the HTTP server separately:

```bash
gnosis-mcp serve --transport streamable-http --rest --watch ./docs
```

## v0.11 reminders

- Default GNOSIS_MCP_CHUNK_SIZE is now 2000 chars (was 4000).
  Expect finer-grained chunks than older deployments.
- Cross-encoder reranking is off by default and documented as a
  trap for dev docs — the bundled MS-MARCO model lowers quality on
  technical documentation by ~27 nDCG@10. Don't enable without
  measuring against your own corpus via /gnosis:tune full.
- Hybrid search (--semantic on /gnosis:search) often produces
  identical rankings to keyword on vocabulary-matched corpora. Not a
  bug — it just means BM25 is already nailing it. See
  [bench-experiments](https://gnosismcp.com/doc/docs/bench-experiments-2026-04-18).
