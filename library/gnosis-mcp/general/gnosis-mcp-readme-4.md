---
title: "gnosis-mcp README: Documentation"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use gnosis-mcp README: Documentation."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-readme.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-readme-3.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-readme-5.md
---

# gnosis-mcp README

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/README.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use gnosis-mcp README: Documentation.

## Documentation

Canonical index — every topic is one hop away: [docs/overview.md](https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/overview.md).

The handful most readers need:

- [Install & client setup](https://github.com/nicholasglazer/gnosis-mcp/blob/main/llms-install.md) — every editor's copy-paste config, Windows paths, write mode, embeddings
- [CLI](https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/cli.md) — every subcommand and flag
- [Configuration](https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/config.md) — all GNOSIS_MCP_* env vars
- [MCP tools & resources](https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/tools.md) — what your agent can call, and what each returns
- [Deployment](https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/deployment.md) — Docker, systemd, reverse proxy, security checklist
- [Troubleshooting](https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/troubleshooting.md) — first-run failures and how to recover
- [Benchmarks](https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/benchmarks.md) — reproducible retrieval and latency numbers

Also in docs/: [REST API](https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/rest-api.md) · [embeddings service](https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/embeddings-service.md) · [how we measure search](https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/how-we-measure-search.md) · [reranker experiments](https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/bench-experiments-2026-04-18.md) · [releasing](https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/releasing.md).

## Tools

Gnosis MCP exposes nine tools and three resources over [MCP](https://modelcontextprotocol.io/). Your AI agent calls these automatically when it needs information from your docs:

| Tool                 | What it does                                                       | Mode  |
| -------------------- | ------------------------------------------------------------------ | ----- |
| search_docs        | Search by keyword or hybrid semantic+keyword                       | Read  |
| get_doc            | Retrieve a full document by path                                   | Read  |
| get_related        | Find linked/related documents (multi-hop, relation type filtering) | Read  |
| search_git_history | Search indexed git commit history                                  | Read  |
| get_context        | Usage-weighted context summary                                     | Read  |
| get_graph_stats    | Knowledge graph topology: orphans, hubs, relation distribution     | Read  |
| upsert_doc         | Create or replace a document                                       | Write |
| delete_doc         | Remove a document and its chunks                                   | Write |
| update_metadata    | Change title, category, tags                                       | Write |

The six read tools are always advertised. The three write tools require GNOSIS_MCP_WRITABLE=true — without it they are withdrawn from tools/list entirely, so a read-only client is never handed a tool it cannot call.

| Resource URI           | Returns                                            |
| ---------------------- | -------------------------------------------------- |
| gnosis://docs        | All documents — path, title, category, chunk count |
| gnosis://docs/{path} | Full document content                              |
| gnosis://categories  | Categories with document counts                    |
