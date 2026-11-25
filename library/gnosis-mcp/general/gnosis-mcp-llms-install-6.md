---
title: "Gnosis MCP — Installation Guide: Optional: Add Semantic Search"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/llms-install.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Gnosis MCP — Installation Guide: Optional: Add Semantic Search."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-llms-install.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-llms-install-5.md
---

# Gnosis MCP — Installation Guide

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/llms-install.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Gnosis MCP — Installation Guide: Optional: Add Semantic Search.

## Optional: Add Semantic Search

Keyword search works immediately. For semantic search (finding docs by meaning, not just keywords):

### SQLite (local ONNX — no API key needed)

1. Install with embeddings: pip install gnosis-mcp[embeddings]
2. Ingest with embeddings: gnosis-mcp ingest ./docs/ --embed (downloads 23MB MongoDB/mdbr-leaf-ir on first run)
3. Search with hybrid mode: gnosis-mcp search "how does billing work" --embed

Or embed existing chunks: gnosis-mcp embed (auto-detects local provider).

To get hybrid search for MCP tool calls (not just the CLI), set GNOSIS_MCP_EMBED_PROVIDER=local in the MCP server's env block. Without it, the server returns keyword-only results regardless of whether your chunks are embedded:

```json
{
  "mcpServers": {
    "gnosis": {
      "command": "gnosis-mcp",
      "args": ["serve"],
      "env": {
        "GNOSIS_MCP_EMBED_PROVIDER": "local"
      }
    }
  }
}
```

Override the model with GNOSIS_MCP_EMBED_MODEL=<huggingface-repo-id> if you want something other than the default MongoDB/mdbr-leaf-ir. If auto-embed fails (network down, wrong model name, missing tokenizer), the server logs a warning and falls back to keyword-only — tool calls never crash because of it.

### PostgreSQL (remote providers)

1. Install with PostgreSQL: pip install gnosis-mcp[postgres]
2. Enable pgvector: CREATE EXTENSION IF NOT EXISTS vector;
3. Backfill embeddings: gnosis-mcp embed --provider openai (or --provider ollama for local Ollama)
4. Search with --embed flag: gnosis-mcp search "how does billing work" --embed

## Optional: Custom Search Function (PostgreSQL)

If you have a PostgreSQL function for hybrid semantic+keyword search:

```json
{
  "env": {
    "GNOSIS_MCP_DATABASE_URL": "postgresql://...",
    "GNOSIS_MCP_SEARCH_FUNCTION": "my_schema.my_search_function"
  }
}
```

Your function must accept (p_query_text text, p_categories text[], p_limit integer) and return (file_path, title, content, category, combined_score).
