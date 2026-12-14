---
title: "Auto Prompt Caching: Provider support"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/prompt-caching.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Auto Prompt Caching: Provider support."
relates_to:
  - by-subject/bifrost/features/bifrost-features-prompt-caching.md
  - by-subject/bifrost/features/bifrost-features-prompt-caching-3.md
---

# Auto Prompt Caching

> Source: https://docs.getbifrost.ai/features/prompt-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Auto Prompt Caching: Provider support.

## Provider support

Bifrost injects one internal marker shape and each provider translates it to its own
wire format. The capability gate is evaluated per model, not per provider, so a
provider that serves both explicit-caching and implicit-caching models only injects on
the former.

| Provider | Models that take a marker | Wire format | TTL |
| - | - | - | - |
| Anthropic | All Claude models | cache_control: {"type": "ephemeral"} on the content block | 5m default, 1h with ttl |
| Vertex AI | Claude models only. Gemini caches through a server-side cachedContent resource, so injection is a no-op there | cache_control | 5m default, 1h with ttl |
| Bedrock | Claude and Amazon Nova on the Converse API. gpt-5.6 ids that resolve to the Mantle surface, or that a key with use_openai_endpoints sends to /openai/v1, take prompt_cache_breakpoint but follow the Bedrock Mantle row for block-level TTLs: Mantle rejects prompt_cache_breakpoint.ttl, so Bifrost drops a caller-sent ttl. A gpt-5.6 id served by Converse (cross-region ids such as global.openai.gpt-5.6-luna on a default key) gets Bedrock's implicit, best-effort prefix caching with no marker at all. Mid-conversation role: "system" messages are inlined in place for every model family so the cached prefix stays stable across turns | cachePoint block | Claude only. Nova accepts only the default and returns 400 for 1h |
| Bedrock Mantle | Claude, Amazon Nova, and the gpt-5.6 family | cachePoint for Claude and Nova, prompt_cache_breakpoint for gpt-5.6 | Same as Bedrock. On gpt-5.6 and later only 30m exists: Mantle rejects prompt_cache_breakpoint.ttl, so Bifrost drops a caller-sent ttl |

## Provider support (cont. 1)

| Provider | Models that take a marker | Wire format | TTL |
| - | - | - | - |
| OpenAI | gpt-5.6 family and later, on the Responses API and Chat Completions. Earlier models cache implicitly and the marker is stripped | prompt_cache_breakpoint on the block. The request stays in the default implicit mode, which honours the breakpoint and still looks back over earlier message endings. Send prompt_cache_options.mode: "explicit" yourself to opt into explicit-only caching | 30m default. On the Responses API, "12h" is forwarded both per block (prompt_cache_breakpoint.ttl) and request-wide (prompt_cache_options.ttl). Chat Completions rejects the block field and accepts only "30m" request-wide, so Bifrost drops anything else there and the write is 30m. A translated cache_control marker is not promoted to 12h |
| Azure OpenAI | gpt-5.6 family and later, on the Responses API and Chat Completions | Same as OpenAI | Same as OpenAI |
| OpenRouter | Claude models | cache_control (Chat) or prompt_cache_breakpoint (Responses), converted upstream | 5m default, 1h with ttl |
| Custom providers | Follow the base provider they wrap | Same as the base provider | Same as the base provider |
| Gemini, DeepSeek, Groq, xAI, Mistral, and other implicit-caching providers | None | Not applicable, injection is a no-op | Not applicable |

> [!NOTE]
>
> The Prompt Caching tab appears in the provider sheet for every provider, including
> those where injection is a no-op. Saving auto_inject: true on an implicit-caching
> provider is harmless: the capability gate answers false for every model, so no marker is
> ever sent. The setting starts working the moment that provider gains a model that
> accepts explicit markers.

## Provider support (cont. 2)

See the provider guides for the full cache-control semantics of each dialect:
[Anthropic](by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic.md),
[Bedrock](by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md),
[OpenAI](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md),
[Vertex](by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex.md),
[OpenRouter](by-subject/bifrost/providers/bifrost-providers-supported-providers-openrouter.md), and
[Gemini](by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini.md).
