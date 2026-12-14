---
title: "agentmemory README: LLM Providers (cont. 1)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: LLM Providers (cont. 1)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-25.md
  - by-subject/agentmemory/general/agentmemory-readme-27.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: LLM Providers (cont. 1).

## LLM Providers (cont. 1)

| Provider | Config | Notes |
|----------|--------|-------|
| No-op (default) | No config needed | LLM-backed compress/summarize is disabled. Synthetic compression and BM25 recall still work. See AGENTMEMORY_ALLOW_AGENT_SDK below if you used to rely on the Claude-subscription fallback. |
| Anthropic API | AGENTMEMORY_LLM_PROVIDER=anthropic + ANTHROPIC_API_KEY | Per-token billing |
| MiniMax | AGENTMEMORY_LLM_PROVIDER=minimax + MINIMAX_API_KEY | Anthropic-compatible |
| Gemini | AGENTMEMORY_LLM_PROVIDER=gemini + GEMINI_API_KEY or GOOGLE_API_KEY | Gemini embeddings require EMBEDDING_PROVIDER=gemini and GEMINI_API_KEY |
| OpenRouter | AGENTMEMORY_LLM_PROVIDER=openrouter + OPENROUTER_API_KEY | Any model |
| OpenAI API | AGENTMEMORY_LLM_PROVIDER=openai + OPENAI_API_KEY | Default gpt-5.6-luna, override with OPENAI_MODEL |
| Local (Ollama / LM Studio / vLLM / llama.cpp) | AGENTMEMORY_LLM_PROVIDER=openai + OPENAI_API_KEY=local + OPENAI_BASE_URL=http://localhost:11434/v1 (Ollama) or http://localhost:1234/v1 (LM Studio) + OPENAI_MODEL=<your model> | Anything OpenAI-API-compatible. Zero cost, runs on your hardware. See Local models below. |
| Claude subscription fallback | AGENTMEMORY_ALLOW_AGENT_SDK=true | Opt-in only. Spawns @anthropic-ai/claude-agent-sdk sessions; it used to cause unbounded Stop-hook recursion, so it is no longer the default. If an LLM provider key is also present and AGENTMEMORY_LLM_PROVIDER is unset, agentmemory does not pick either one and runs zero-LLM until you add AGENTMEMORY_LLM_PROVIDER=<provider> or AGENTMEMORY_LLM_PROVIDER=agent-sdk. A key claimed by EMBEDDING_PROVIDER does not count. |

## LLM Providers (cont. 2)

OpenRouter reasoning models can spend the whole MAX_TOKENS budget thinking and return a blank or cut-off answer. When that happens on OpenRouter, agentmemory retries once with max(4096, 2 × MAX_TOKENS) tokens, capped at 16384. The retry has to finish inside the same AGENTMEMORY_LLM_TIMEOUT_MS budget and at least 2 s before the caller's own timeout (compression, summary, reflection or consolidation), and is skipped when less than 1 s of that is left. A blank answer is not retried when another provider from FALLBACK_PROVIDERS comes next; that provider gets the time instead. The retry answer is used when it finished normally, or was cut off but is at least as long as the first one. Otherwise (blank, shorter and cut off, stopped for another reason such as a content filter, failed or out of time) the first partial answer is used, as before. The retry is billed like any other completion. Set OPENROUTER_RETRY_INCOMPLETE=false to turn it off, and OPENROUTER_REASONING_EFFORT=low (or none, minimal, medium, high, xhigh, max) to send OpenRouter's reasoning.effort so less of the budget goes to reasoning. Gemini does not get either.
