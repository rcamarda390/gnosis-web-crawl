---
title: "Configuration"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/configuration.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Configuration."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration-2.md
---

# Configuration

> Source: https://www.agent-memory.dev/docs/configuration.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration.

> Every agentmemory environment flag for LLM providers, embeddings, auth, search tuning, ports, and bridges, read from ~/.agentmemory/.env.
agentmemory runs keyless by default: no LLM key and no embedding key are required. The REST API itself requires a bearer token by default; see Auth below. Copy .env.example to ~/.agentmemory/.env (agentmemory init does this) and uncomment only what you need. agentmemory doctor verifies which flags the daemon actually reads.

## Apply a configuration change

agentmemory reads ~/.agentmemory/.env once, when the worker starts. There is no reload command. After you change .env, restart:
```bash theme={"dark"}
npx @agentmemory/agentmemory stop
npx @agentmemory/agentmemory
```
\* A value in the shell environment wins over the same name in .env, but only for a daemon started from that shell.
\* Inline # comments in unquoted .env values are stripped before the worker sees them; quoted # is kept.
\* Each start writes the Compose project file again with the current .env values. If a service manager runs the daemon, follow the steps in [Background service](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).
\* Shared hooks read AGENTMEMORY\_INJECT\_CONTEXT from the agent environment first, then from ~/.agentmemory/.env. Only true enables injection. Hooks also fall back to AGENTMEMORY\_URL in that file. Set AGENTMEMORY\_ENRICH\_TIMEOUT\_MS in the agent environment and restart the agent after changing its environment.
\* AGENTMEMORY\_ENV\_FILE points the daemon and clients at another config file.

## LLM provider

agentmemory sends session content to an LLM provider only after you choose one. Set AGENTMEMORY\_LLM\_PROVIDER to anthropic, openai, gemini, openrouter, or minimax, and set that provider's key. A key on its own does nothing, whether it is in ~/.agentmemory/.env or in your shell.
```bash theme={"dark"}
AGENTMEMORY\_LLM\_PROVIDER=anthropic
ANTHROPIC\_API\_KEY=sk-ant-...
```
> [!NOTE]
>
> No key is required to run. Without a chosen provider, observations are indexed via zero-LLM synthetic compression and hybrid search still works; LLM summarization, reflection, consolidation, graph extraction, and crystallization stay off. If a provider key is present but no provider is chosen, the daemon prints the exact line to add at startup, and agentmemory doctor, agentmemory status, and the viewer show the same hint.
| Variable | Effect |
| - | - |
| AGENTMEMORY\_LLM\_PROVIDER | The LLM provider agentmemory may use: anthropic, openai, gemini, openrouter, or minimax. Case-insensitive. An unknown name, or a chosen provider without its key, keeps LLM features off and prints a notice |
| OPENAI\_API\_KEY | Key for the OpenAI-compatible LLM provider (DeepSeek, LiteLLM, vLLM, LM Studio, Ollama via /v1) when AGENTMEMORY\_LLM\_PROVIDER=openai, and for OpenAI embeddings when EMBEDDING\_PROVIDER=openai |
| OPENAI\_BASE\_URL | Override for OpenAI-compatible providers (default https://api.openai.com) |
| OPENAI\_MODEL | Default OpenAI-compatible chat model (gpt-5.6-luna) |
| ANTHROPIC\_API\_KEY | Anthropic provider |
| ANTHROPIC\_MODEL | Default Anthropic model (claude-sonnet-5) |
| ANTHROPIC\_BASE\_URL | Override for Anthropic-compatible proxies |
| GEMINI\_API\_KEY | Gemini provider; takes precedence over GOOGLE\_API\_KEY |
| GOOGLE\_API\_KEY | Alias for GEMINI\_API\_KEY when set alone |
| GEMINI\_MODEL | Default Gemini model (gemini-3.7-flash) |
| OPENROUTER\_API\_KEY | OpenRouter provider |
| OPENROUTER\_MODEL | Default OpenRouter model (anthropic/claude-sonnet-5) |
