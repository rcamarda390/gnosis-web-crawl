---
title: "GitHub Copilot: 1. Chat Completions"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/github-copilot.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use GitHub Copilot: 1. Chat Completions."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-github-copilot.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-github-copilot-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-github-copilot-4.md
---

# GitHub Copilot

> Source: https://docs.getbifrost.ai/providers/supported-providers/github-copilot.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use GitHub Copilot: 1. Chat Completions.

## 1. Chat Completions

Identical to [OpenAI Chat Completions](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md),
including tool calls, streaming and vision.

Claude models (any model whose name contains claude, or an alias with
model_family: "anthropic") are sent to Copilot's /v1/messages endpoint and converted with
Bifrost's Anthropic converters. Everything else goes to /chat/completions.

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "github-copilot/gpt-5.5",
    "messages": [{ "role": "user", "content": "Explain a Go channel in two sentences." }]
  }'
```

> [!NOTE]
>
> A long stream started within the last minute of a Copilot token's life can fail partway.
> Bifrost refreshes with a sixty second margin, which covers ordinary traffic; a very long
> agentic stream is the exposed case.

## 2. Responses API

Routed per model:

| Model | Copilot endpoint |
| - | - |
| Claude models | /v1/messages, so thinking, cache control and tool search reach Claude natively |
| OpenAI models (gpt-*, o-series), including responses-only models such as gpt-5.x-codex | /responses |
| Everything else (Gemini, Grok, ...) | converted through /chat/completions |

A supported_endpoints entry for the model in the Bifrost datasheet overrides the OpenAI
default in both directions.

Bifrost's Anthropic-compatible route (/anthropic/v1/messages, used by Claude Code and the
Anthropic SDKs) reaches Copilot Claude models the same way:

```bash theme={null}
curl -X POST http://localhost:8080/anthropic/v1/messages \
  -H "Content-Type: application/json" \
  -H "anthropic-version: 2023-06-01" \
  -d '{
    "model": "github-copilot/claude-sonnet-4.6",
    "max_tokens": 256,
    "messages": [{ "role": "user", "content": "Explain a Go channel in two sentences." }]
  }'
```

> [!NOTE]
>
> Copilot documents no Anthropic feature list for /v1/messages. Bifrost forwards the
> features GitHub's own VS Code client uses (interleaved thinking, context editing, tool
> search and deferred tool loading) and strips undocumented server tools such as
> web_search and code_execution. network_config.beta_header_overrides can opt a beta
> header back in.

## 3. Embeddings

```bash theme={null}
curl -X POST http://localhost:8080/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "github-copilot/text-embedding-3-small",
    "input": "Explain a Go channel in two sentences."
  }'
```

## 4. List Models

```bash theme={null}
curl http://localhost:8080/v1/models?provider=github-copilot
```

Returns what your plan and organization policy actually allow, which may be narrower than
GitHub's published catalog.

## 5. Cost tracking

> [!WARNING]
>
> Bifrost logs \$0 for every Copilot request today. No github-copilot pricing rows exist
> in the Bifrost datasheet, so there is nothing for the cost engine to apply. That is a
> reporting gap, not free usage: GitHub still bills you.

Copilot bills GitHub AI Credits at 1 credit = \$0.01, converted from token counts at
per-model rates. The rate card is per model and covers input, output and cached-input
tokens, with some models (the GPT-5.6 family, and Anthropic models) adding a separate
cache-write cost. Code completions and next edit suggestions are not billed in credits at
all. Separately, subscribers who stayed on a legacy annual plan are still billed in premium
requests rather than credits.

Bifrost's cost engine can express that shape: input_cost_per_token,
output_cost_per_token, cache_read_input_token_cost and cache_creation_input_token_cost
map onto GitHub's four token categories, so no new pricing field is needed. What is missing
is the data. Until per-model rows are published, or you add
[custom pricing](by-subject/bifrost/providers/bifrost-providers-custom-pricing.md) for the models you use, cost stays \$0.

See [Models and pricing for GitHub Copilot](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)
for the current per-model rate card.
