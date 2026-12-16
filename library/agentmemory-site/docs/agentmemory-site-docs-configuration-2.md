---
title: "Configuration: LLM provider (cont. 1)"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/configuration.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Configuration: LLM provider (cont. 1)."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration-3.md
---

# Configuration

> Source: https://www.agent-memory.dev/docs/configuration.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: LLM provider (cont. 1).

## LLM provider (cont. 1)

| OPENROUTER\_REASONING\_EFFORT | Sends OpenRouter's reasoning: { effort } field (max, xhigh, high, medium, low, minimal, or none); unset sends nothing |
| OPENROUTER\_RETRY\_INCOMPLETE | Set to false to disable OpenRouter's single retry on token-limit or blank completions |
| MINIMAX\_API\_KEY | MiniMax provider |
| MINIMAX\_MODEL | Default MiniMax model (MiniMax-M3) |
| MAX\_TOKENS | Cap LLM completion tokens for compression and summarize calls (4096). On OpenRouter, a completion that hits the token limit or returns blank is retried once with max(4096, 2 × MAX\_TOKENS) capped at 16384 within the same deadline (skipped if MAX\_TOKENS >= 16384, deadline \< 3 s away, or blank with FALLBACK\_PROVIDERS next) |
| AGENTMEMORY\_LLM\_TIMEOUT\_MS | Outbound LLM and embedding timeout shared by every raw-fetch provider (60000) |
| AGENTMEMORY\_COMPRESS\_TIMEOUT\_MS | Time budget for one compression run, 1000 to 600000 (60000). Raise it for slow or local models |
| AGENTMEMORY\_SUMMARY\_TIMEOUT\_MS | Time budget for the summary of a large session (120000) |
| AGENTMEMORY\_REFLECT\_BUDGET\_MS | Time budget for a scheduled reflection run, at least 60000 (600000). Reflection starts another LLM call only while it still fits |
| AGENTMEMORY\_ALLOW\_AGENT\_SDK=true | Opt into Claude-subscription child sessions; off by default. If an LLM provider key is also present, choose that provider or set AGENTMEMORY\_LLM\_PROVIDER=agent-sdk; without a choice neither is used. A key claimed by EMBEDDING\_PROVIDER does not count |
| FALLBACK\_PROVIDERS | Comma-separated chain tried after the primary provider errors; ignored while no LLM provider is chosen |
> [!NOTE]
>
> agentmemory no longer reads OPENAI\_API\_KEY\_FOR\_LLM. Any value, including false, changes nothing, so it is not an off switch. To use an OpenAI key for embeddings only, set EMBEDDING\_PROVIDER=openai and leave AGENTMEMORY\_LLM\_PROVIDER unset or set to another provider. See [Models](by-subject/agentmemory-site/docs/agentmemory-site-docs-models.md).

## Embedding provider

Embeddings run only for the provider EMBEDDING\_PROVIDER names. agentmemory never picks an embedding provider from a key alone. Set EMBEDDING\_PROVIDER=local to use the on-device Xenova/all-MiniLM-L6-v2 model (384 dimensions) without an API key and without sending anything off your machine. With EMBEDDING\_PROVIDER unset, search uses BM25 and the graph. If a cloud embedding key is present without a choice, startup, agentmemory doctor, and agentmemory status show the line to add.
| Variable | Effect |
| - | - |
| EMBEDDING\_PROVIDER | local (on-device), or a cloud provider: openai, voyage, cohere, gemini, or openrouter. A cloud provider also needs its key |
| VOYAGE\_API\_KEY | Voyage embeddings, optimized for code |
| COHERE\_API\_KEY | Cohere embeddings |
| OPENAI\_EMBEDDING\_MODEL | Embedding model when provider is openai (text-embedding-3-small) |
| OPENAI\_EMBEDDING\_DIMENSIONS | Required when the model is not in the known-models table (1536) |
| OPENAI\_EMBEDDING\_API\_KEY | Embeddings-only key; wins over OPENAI\_API\_KEY for embeddings. A blank value counts as unset |
| OPENROUTER\_EMBEDDING\_MODEL | Embedding model when provider is openrouter |
