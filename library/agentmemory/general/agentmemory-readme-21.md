---
title: "agentmemory README: Key Capabilities (cont. 2)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Key Capabilities (cont. 2)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-20.md
  - by-subject/agentmemory/general/agentmemory-readme-22.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Key Capabilities (cont. 2).

## Key Capabilities (cont. 2)

For [budgeted recall](by-subject/agentmemory/docs/agentmemory-docs-recall.md), set targetLayer to memory for saved decisions or observation for captured activity. Request format: "narrative" with a token_budget to read matching passages. Check content_truncated and excluded_by_budget before drawing conclusions. [Expand the source](by-subject/agentmemory/docs/agentmemory-docs-recall.md) with the same project and agent filters.

Filtered memory_recall expands its ranked candidate window until it fills the requested result limit, exhausts the candidate source, or reaches 1,000 candidates. This bound limits work for queries with many unrelated matches. Results can contain fewer items when qualifying records rank below that budget.

The vector index checkpoints to buckets. A fresh index schedules its first checkpoint within five seconds of vector work; later checkpoints use AGENTMEMORY_INDEX_SAVE_INTERVAL_MS (10 minutes by default). Startup can replay persisted pending vector changes without calling the embedding provider. Checkpoints clear the log entries they cover; both checkpoints and pending entries are still subject to the state backend's persistence window. For older documents without vectors, AGENTMEMORY_VECTOR_BACKFILL=all opts into a bounded backfill at startup, capped by AGENTMEMORY_VECTOR_BACKFILL_MAX (500). Keep the opt-in set across restarts to process more documents. See [source and vector recovery](by-subject/agentmemory/docs/agentmemory-docs-reliability-source-and-vector-recovery.md). /agentmemory/status and the viewer show the pending log size and the backfill state.

BM25 tokenizes Greek, Cyrillic, Hebrew, Arabic, and accented Latin out of the box. For Chinese / Japanese / Korean memories, install the optional segmenters (npm install @node-rs/jieba tiny-segmenter) to split CJK runs into word-level tokens; without them, agentmemory soft-falls to whole-run tokenization and prints a one-time hint on stderr.

## Embedding providers

Vector embeddings are disabled by default. To opt into free on-device semantic embeddings, add this to ~/.agentmemory/.env and restart agentmemory:

```env
EMBEDDING_PROVIDER=local
```

The normal npm install includes the optional @huggingface/transformers runtime. The first embedding request downloads Xenova/all-MiniLM-L6-v2, so it needs network access and can take longer; subsequent inference runs on-device. Remote embedding providers run only when EMBEDDING_PROVIDER names one of them (gemini, openai, voyage, cohere, openrouter) and its key is set. A key on its own never turns on remote embeddings.

| Provider | Model | Cost | Notes |
|---|---|---|---|
| Local (recommended opt-in) | all-MiniLM-L6-v2 | Free | On-device after the first model download |
| Gemini | gemini-embedding-001 | Free tier | AgentMemory requests 768 dimensions |
| OpenAI | text-embedding-3-small | [Provider pricing](https://openai.com/api/pricing/) | Remote embeddings |
| Voyage AI | voyage-code-3 | Paid | Optimized for code |
| Cohere | embed-english-v3.0 | Free trial | General purpose |
| OpenRouter | openai/text-embedding-3-small | Varies | Override with OPENROUTER_EMBEDDING_MODEL |

<h2 id="mcp-server"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-mcp.svg"><img src="assets/tags/section-mcp.svg" alt="MCP Server" height="32" /></picture></h2>

The personal daemon registry contains 54 tools, 6 resources, and 3 prompts. A separate workspace connection offers 14 workspace tools for token-scoped memory and jobs.

## Embedding providers (cont. 1)

> MCP shim vs full server: the published @agentmemory/mcp package is a thin shim. In proxy mode it lists the tools enabled on the running daemon at AGENTMEMORY_URL. When the daemon is unreachable and proxy mode is not required, the shim offers a 7-tool local set (memory_save, memory_recall, memory_smart_search, memory_sessions, memory_export, memory_audit, memory_governance_delete). The AGENTMEMORY_TOOLS=core|all env var is a *server-side* flag; setting it in the shim's env block has no effect. If you see only the fallback tools, start the daemon or point AGENTMEMORY_URL to your running deployment.
