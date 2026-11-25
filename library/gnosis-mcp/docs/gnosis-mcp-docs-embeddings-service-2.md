---
title: "gnosis-mcp as your self-hosted embeddings service: Throughput, roughly"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/embeddings-service.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use gnosis-mcp as your self-hosted embeddings service: Throughput, roughly."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-embeddings-service.md
---

# gnosis-mcp as your self-hosted embeddings service

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/embeddings-service.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use gnosis-mcp as your self-hosted embeddings service: Throughput, roughly.

## Throughput, roughly

On a modern 6-core x86 CPU (e.g. Intel i5-12500), with INT8 quantized ONNX:

| Model | Single-query latency | Batch-32 throughput |
|---|---|---|
| mdbr-leaf-ir | 5-15 ms | 200-300/sec |
| multilingual-e5-base | 20-50 ms | 80-150/sec |
| multilingual-e5-large | 50-150 ms | 30-60/sec |
| bge-m3 | 80-200 ms | 15-40/sec |

For one-time bulk ingest of 20k chunks with multilingual-e5-large: roughly 10-15 minutes on a single CPU.

## Deployment tips

- Pin CPU cores with --cpuset-cpus="8-11" to keep embedding work from contending with your database for memory bandwidth.
- Mount /root/.cache/huggingface as a volume so model downloads survive container restarts.
- Use PostgreSQL backend (GNOSIS_MCP_DATABASE_URL=postgresql://...) for production — concurrent reads + better recovery than SQLite.
- Set a real GNOSIS_MCP_API_KEY — gnosis-mcp will accept requests without one, but if your instance is reachable from outside your network anyone can use it.
- Behind a reverse proxy, expose only /v1/embed, /health, and (if you want it) /api/search. Mount /mcp only if you actually need MCP-protocol access.

## What it doesn't do (yet)

- No /metrics Prometheus endpoint (planned).
- No batched async API with backpressure (planned).
- No multi-model-in-one-process routing — one model per gnosis-mcp instance.

If you need any of these for a real deployment, file an issue at <https://github.com/nicholasglazer/gnosis-mcp/issues> and tell us what your traffic shape looks like.

## Pooling (v0.17.6+)

GNOSIS_MCP_EMBED_POOLING selects how token vectors become one sentence vector for the local
provider: mean (default; e5, MiniLM, mdbr-leaf) or cls (first token; BGE dense models such as
BAAI/bge-m3 are trained on it and lose ranking quality under mean pooling — top-1 mostly
survives, the rest of the ranking flattens). Pick the mode the model card specifies.
