---
title: "agentmemory README: Key Capabilities (cont. 2)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: Key Capabilities (cont. 2)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-17.md
  - by-subject/agentmemory/general/agentmemory-readme-19.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: Key Capabilities (cont. 2).

## Key Capabilities (cont. 2)

Vectors survive a crash or force-kill. The vector index is saved in buckets at most every AGENTMEMORY_INDEX_SAVE_INTERVAL_MS (10 minutes). Every vector added or removed in between is also written right away to a small pending log in the state store, and the next start replays it without calling the embedding provider. Each successful save empties the log. For older documents without vectors, AGENTMEMORY_VECTOR_BACKFILL=all opts into a bounded backfill at startup, capped by AGENTMEMORY_VECTOR_BACKFILL_MAX (500). Keep the opt-in set across restarts to process more documents. See [source and vector recovery](by-subject/agentmemory/docs/agentmemory-docs-reliability-source-and-vector-recovery.md). /agentmemory/status and the viewer show the pending log size and the backfill state. Keyless installs write nothing.

BM25 tokenizes Greek, Cyrillic, Hebrew, Arabic, and accented Latin out of the box. For Chinese / Japanese / Korean memories, install the optional segmenters (npm install @node-rs/jieba tiny-segmenter) to split CJK runs into word-level tokens; without them, agentmemory soft-falls to whole-run tokenization and prints a one-time hint on stderr.

## Embedding providers

Keyless installs disable vector embeddings: mem::search uses BM25, while smart-search can also use existing structural graph data. To opt into free on-device semantic embeddings, add this to ~/.agentmemory/.env and restart agentmemory:

```env
EMBEDDING_PROVIDER=local
```

The normal npm install includes the optional @huggingface/transformers runtime. The first embedding request downloads Xenova/all-MiniLM-L6-v2, so it needs network access and can take longer; subsequent inference runs on-device. Remote embedding providers run only when EMBEDDING_PROVIDER names one of them (gemini, openai, voyage, cohere, openrouter) and its key is set. A key on its own never turns on remote embeddings.

| Provider | Model | Cost | Notes |
|---|---|---|---|
| Local (recommended opt-in) | all-MiniLM-L6-v2 | Free | On-device after the first model download |
| Gemini | gemini-embedding-001 | Free tier | 100+ languages, 768/1536/3072 dims (MRL), 2048-token input. Replaces text-embedding-004 ([deprecated, shutdown Jan 14, 2026](https://ai.google.dev/gemini-api/docs/deprecations)) |
| OpenAI | text-embedding-3-small | [Provider pricing](https://openai.com/api/pricing/) | Remote embeddings |
| Voyage AI | voyage-code-3 | Paid | Optimized for code |
| Cohere | embed-english-v3.0 | Free trial | General purpose |
| OpenRouter | Any model | Varies | Multi-model proxy |

<h2 id="mcp-server"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-mcp.svg"><img src="assets/tags/section-mcp.svg" alt="MCP Server" height="32" /></picture></h2>

54 tools, 6 resources, 3 prompts, and 17 skills.

## Embedding providers (cont. 1)

> MCP shim vs full server: the published @agentmemory/mcp package is a thin shim. It exposes the full 54-tool surface only when it can reach a running agentmemory server via AGENTMEMORY_URL (proxy mode). With no server reachable, the shim falls back to a 7-tool local set (memory_save, memory_recall, memory_smart_search, memory_sessions, memory_export, memory_audit, memory_governance_delete). The AGENTMEMORY_TOOLS=core|all env var is a *server-side* flag; setting it in the shim's env block has no effect. If you see only 7 tools in Cursor / OpenCode / Gemini CLI, start npx -y @agentmemory/agentmemory@latest (or connect to a self-hosted server) and set AGENTMEMORY_URL=http://localhost:3111.
