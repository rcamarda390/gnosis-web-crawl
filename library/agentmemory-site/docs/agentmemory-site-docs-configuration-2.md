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

| Variable | Effect |
| - | - |
| AGENTMEMORY_LLM_PROVIDER | The LLM provider agentmemory may use: anthropic, openai, gemini, openrouter, or minimax. Case-insensitive. An unknown name, or a chosen provider without its key, keeps LLM features off and prints a notice |
| OPENAI_API_KEY | Key for the OpenAI-compatible LLM provider (DeepSeek, LiteLLM, vLLM, LM Studio, Ollama via /v1) when AGENTMEMORY_LLM_PROVIDER=openai, and for OpenAI embeddings when EMBEDDING_PROVIDER=openai |
| OPENAI_BASE_URL | Override for OpenAI-compatible providers (default https://api.openai.com) |
| OPENAI_MODEL | Default OpenAI-compatible chat model (gpt-5.6-luna) |
| ANTHROPIC_API_KEY | Anthropic provider |
| ANTHROPIC_MODEL | Default Anthropic model (claude-sonnet-5) |
| ANTHROPIC_BASE_URL | Override for Anthropic-compatible proxies |
| GEMINI_API_KEY | Gemini provider; takes precedence over GOOGLE_API_KEY |
| GOOGLE_API_KEY | Alias for GEMINI_API_KEY when set alone |
| GEMINI_MODEL | Default Gemini model (gemini-3.7-flash) |
| OPENROUTER_API_KEY | OpenRouter provider |
| OPENROUTER_MODEL | Default OpenRouter model (anthropic/claude-sonnet-5) |
| OPENROUTER_REASONING_EFFORT | Sends OpenRouter's reasoning: { effort } field (max, xhigh, high, medium, low, minimal, or none); unset sends nothing |
| OPENROUTER_RETRY_INCOMPLETE | Set to false to disable OpenRouter's single retry on token-limit or blank completions |
| MINIMAX_API_KEY | MiniMax provider |
| MINIMAX_MODEL | Default MiniMax model (MiniMax-M3) |
| MAX_TOKENS | Cap LLM completion tokens for compression and summarize calls (4096). On OpenRouter, a completion that hits the token limit or returns blank is retried once with max(4096, 2 × MAX_TOKENS) capped at 16384 within the same deadline (skipped if MAX_TOKENS >= 16384, deadline \< 3 s away, or blank with FALLBACK_PROVIDERS next) |
| AGENTMEMORY_LLM_TIMEOUT_MS | Outbound LLM and embedding timeout shared by every raw-fetch provider (60000) |

## LLM provider (cont. 2)

| Variable | Effect |
| - | - |
| AGENTMEMORY_COMPRESS_TIMEOUT_MS | Time budget for one compression run, 1000 to 600000 (60000). Raise it for slow or local models |
| AGENTMEMORY_SUMMARY_TIMEOUT_MS | Time budget for the summary of a large session (120000) |
| AGENTMEMORY_REFLECT_BUDGET_MS | Time budget for a scheduled reflection run, at least 60000 (600000). Reflection starts another LLM call only while it still fits |
| AGENTMEMORY_ALLOW_AGENT_SDK=true | Opt into Claude-subscription child sessions; off by default. If an LLM provider key is also present, choose that provider or set AGENTMEMORY_LLM_PROVIDER=agent-sdk; without a choice neither is used. A key claimed by EMBEDDING_PROVIDER does not count |
| FALLBACK_PROVIDERS | Comma-separated chain tried after the primary provider errors; ignored while no LLM provider is chosen |

> [!NOTE]
>
> agentmemory no longer reads OPENAI_API_KEY_FOR_LLM. Any value, including false, changes nothing, so it is not an off switch. To use an OpenAI key for embeddings only, set EMBEDDING_PROVIDER=openai and leave AGENTMEMORY_LLM_PROVIDER unset or set to another provider. See [Models](by-subject/agentmemory-site/docs/agentmemory-site-docs-models.md).
