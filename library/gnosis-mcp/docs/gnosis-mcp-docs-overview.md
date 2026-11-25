---
title: "Documentation"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/overview.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Documentation."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-overview-2.md
---

# Documentation

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/overview.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Documentation.

gnosis-mcp is a self-hosted MCP server that indexes your docs, git
history, and crawled sites into a searchable knowledge base for AI agents.
Zero config. SQLite default. Hybrid FTS5 + vector with optional
cross-encoder reranking. Python 3.11+, MIT.

This is the canonical documentation. Every topic links in one hop.

## Install

```bash
pip install gnosis-mcp            # core
pip install gnosis-mcp[embeddings] # local ONNX vectors
pip install gnosis-mcp[reranking]  # cross-encoder rerank
pip install gnosis-mcp[postgres]   # production backend
pip install gnosis-mcp[web]        # web crawling
pip install gnosis-mcp[rst,pdf]    # extra input formats
```

pip install "gnosis-mcp[embeddings,postgres,web]" for the full stack.

## 60-second quickstart

```bash
# 1. index your docs
gnosis-mcp ingest ./knowledge

# 2. verify — FTS5, schema, row counts. Non-zero exit means something is wrong
gnosis-mcp check

# 3. wire it into the clients installed here, using the path that exists here
gnosis-mcp setup                # preview
gnosis-mcp setup --write        # apply

# 4. prove it gets used, not just installed
gnosis-mcp doctor

# or serve it yourself (MCP stdio by default — for Claude Code, Cursor, Windsurf, …)
gnosis-mcp serve

# or expose on HTTP with a REST mirror
gnosis-mcp serve --transport streamable-http --rest
```

check must print FTS5: ready and end with Result: healthy (exit 0); keyword
search needs SQLite FTS5, which is compiled into the Python build rather than
guaranteed by it. Failures are covered in
[Troubleshooting](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-troubleshooting.md).

setup is what makes an install reproducible: it resolves the server command for
the machine it runs on, writes each client's entry inside a marker-delimited block
that re-running rewrites in place, and installs the short rule that gives the agent
a reason to prefer gnosis over reading files. doctor then reports what no config
file can — whether a client has actually called the server. Neither writes anything
without --write. See [setup](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli.md) for the client table and
[doctor](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli.md) for the two silent failures it exists to catch.

Point your editor at it. See [llms-install.md](by-subject/gnosis-mcp/general/gnosis-mcp-llms-install.md) for
copy-paste snippets for every popular client.

## Reference

Start here:

- [MCP Tools](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-tools.md) — the six read tools a client sees by default, the
  three write tools GNOSIS_MCP_WRITABLE=true adds, and 3 resources. This is
  the API your LLM sees.
- [CLI](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli.md) — every subcommand (serve, ingest, crawl,
  ingest-git, embed, search, stats, export, diff, check,
  cleanup, prune, fix-link-types, eval, savings, usage, init-db).
- [Configuration](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config.md) — every GNOSIS_MCP_* environment
  variable, grouped by what it controls.
- [REST API](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-rest-api.md) — optional HTTP/JSON mirror on the same port.
- [Deployment](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-deployment.md) — Docker, systemd, reverse proxy,
  Cloudflare Tunnel, security checklist, upgrades.
- [Troubleshooting](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-troubleshooting.md) — common failures and how to
  recover.
- [Benchmarks](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-benchmarks.md) — published QPS / latency numbers with
  methodology you can reproduce.

## Backends

gnosis-mcp has two first-class backends, both maintained in-tree:

|                | SQLite                           | PostgreSQL                                       |
| -------------- | -------------------------------- | ------------------------------------------------ |
| Install        | core                             | [postgres] extra                               |
| Good for       | dev, laptop-scale ≤ 100 k chunks | production, concurrent writers, multi-GB corpora |
| Keyword search | FTS5 + BM25, porter tokenizer    | tsvector + GIN                                   |
| Vector search  | sqlite-vec + HNSW              | pgvector + HNSW                                |
| Hybrid         | Reciprocal Rank Fusion           | Reciprocal Rank Fusion                           |

Both implement the same DocBackend Protocol. Tool API is identical; the
SQL underneath differs.
