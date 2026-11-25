---
title: "gnosis-mcp README: Tools (cont. 1)"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use gnosis-mcp README: Tools (cont. 1)."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-readme.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-readme-4.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-readme-6.md
---

# gnosis-mcp README

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/README.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use gnosis-mcp README: Tools (cont. 1).

## Tools (cont. 1)

With embeddings configured, search_docs fuses keyword and semantic results with Reciprocal Rank Fusion and returns a highlight field carrying the matched terms in <mark> tags — that is what keeps a lookup at a few hundred tokens instead of a full file. get_context is the session-start tool: it ranks documents by how often they are actually retrieved, unless GNOSIS_MCP_ACCESS_LOG=false turns tracking off.

Full reference — every parameter, return shape, error, and the graph relation types (related, content_link, git_co_change, git_ref, plus the typed frontmatter edges): [docs/tools.md](https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/tools.md).

## Configuration

Nothing required for SQLite — zero config works. Override via GNOSIS_MCP_* env vars. The four most-asked:

| Variable                    | Default     | Description                                                                                    |
| --------------------------- | ----------- | ---------------------------------------------------------------------------------------------- |
| GNOSIS_MCP_DATABASE_URL   | SQLite auto | PostgreSQL URL (backend auto-detects) or SQLite file path                                      |
| GNOSIS_MCP_WRITABLE       | false     | Enable upsert_doc / delete_doc / update_metadata                                         |
| GNOSIS_MCP_EMBED_PROVIDER | unset       | local turns on hybrid search (needs [embeddings] extra); or openai / ollama / custom |
| GNOSIS_MCP_API_KEY        | unset       | Optional Bearer auth for every REST endpoint except /health                                  |

The remaining 45 — chunking, search limits, RRF, reranking, crawl, webhooks, column overrides, logging — are documented in [docs/config.md](https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/config.md).

Backend selection is automatic: set GNOSIS_MCP_DATABASE_URL to a postgresql:// URL and it uses PostgreSQL; leave it unset and it uses SQLite at ~/.local/share/gnosis-mcp/docs.db. Override with GNOSIS_MCP_BACKEND=sqlite|postgres. PostgreSQL setup — gnosis-mcp[postgres], gnosis-mcp init-db, CREATE EXTENSION IF NOT EXISTS vector, then gnosis-mcp embed — is in [docs/overview.md](https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/overview.md).

## Embeddings

Semantic search is the one optional add-on most setups want. Local ONNX is the recommended path: zero config, no API key, ~23 MB quantized model ([MongoDB/mdbr-leaf-ir](https://huggingface.co/MongoDB/mdbr-leaf-ir), Apache 2.0) auto-downloaded on first run.

```bash
pip install gnosis-mcp[embeddings]
gnosis-mcp ingest ./docs/ --embed   # ingest + embed in one step
gnosis-mcp embed                    # or backfill existing chunks separately
```

Remote providers work the same way via gnosis-mcp embed --provider openai (needs GNOSIS_MCP_EMBED_API_KEY) or --provider ollama. Model choices, dimensions, the OpenAI-compatible POST /v1/embed service, and pre-computed vectors for your own pipeline: [docs/embeddings-service.md](https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/embeddings-service.md) · [docs/config.md](https://github.com/nicholasglazer/gnosis-mcp/blob/main/docs/config.md#embeddings).

## Available On

[MCP Registry](https://registry.modelcontextprotocol.io) (feeds VS Code MCP gallery and GitHub Copilot) · [PyPI](https://pypi.org/project/gnosis-mcp/) · [mcp.so](https://mcp.so) · [Glama](https://glama.ai) · [cursor.directory](https://cursor.directory)
