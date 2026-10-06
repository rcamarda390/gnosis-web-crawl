---
title: "Auto Prompt Caching: Provider support"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/prompt-caching.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Auto Prompt Caching: Provider support."
relates_to: ["bifrost-features-prompt-caching", "bifrost-features-prompt-caching-3"]
---

# Auto Prompt Caching

> Source: https://docs.getbifrost.ai/features/prompt-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Auto Prompt Caching: Provider support.

## Provider support

Bifrost injects one internal marker shape and each provider translates it to its own
wire format. The capability gate is evaluated per model, not per provider, so a
provider that serves both explicit-caching and implicit-caching models only injects on
the former.

## Provider support (cont. 1)

| Provider | Models that take a marker | Wire format | TTL |
| - | - | - | - |
| Anthropic | All Claude models | `cache_control: {"type": "ephemeral"}` on the content block | `5m` default, `1h` with `ttl` |
| Vertex AI | Claude models only. Gemini caches through a server-side `cachedContent` resource, so injection is a no-op there | `cache_control` | `5m` default, `1h` with `ttl` |
| Bedrock | Claude and Amazon Nova on the Converse API. gpt-5.6 ids that resolve to the Mantle surface, or that a key with `use_openai_endpoints` sends to `/openai/v1`, follow the OpenAI row. A gpt-5.6 id served by Converse (cross-region ids such as `global.openai.gpt-5.6-luna` on a default key) gets Bedrock's implicit, best-effort prefix caching with no marker at all. Mid-conversation `role: "system"` messages are inlined in place for every model family so the cached prefix stays stable across turns | `cachePoint` block | Claude only. Nova accepts only the default and returns 400 for `1h` |
| Bedrock Mantle | Claude, Amazon Nova, and the gpt-5.6 family | `cachePoint` for Claude and Nova, `prompt_cache_breakpoint` for gpt-5.6 | Same as Bedrock |
| OpenAI | gpt-5.6 family on the Responses API. Earlier models cache implicitly, and Chat Completions strips the marker for every model | `prompt_cache_breakpoint` on the block plus `prompt_cache_options.mode: "explicit"` on the request | Ignored |
| Azure OpenAI | gpt-5.6 family on the Responses API | Same as OpenAI | Ignored |
| OpenRouter | Claude models | `cache_control` (Chat) or `prompt_cache_breakpoint` (Responses), converted upstream | `5m` default, `1h` with `ttl` |
| Custom providers | Follow the base provider they wrap | Same as the base provider | Same as the base provider |
| Gemini, DeepSeek, Groq, xAI, Mistral, and other implicit-caching providers | None | Not applicable, injection is a no-op | Not applicable |

## Provider support (cont. 2)

<Info>
  The `Prompt Caching` tab appears in the provider sheet for every provider, including
  those where injection is a no-op. Saving `auto_inject: true` on an implicit-caching
  provider is harmless: the capability gate answers false for every model, so no marker is
  ever sent. The setting starts working the moment that provider gains a model that
  accepts explicit markers.
</Info>

See the provider guides for the full cache-control semantics of each dialect:
[Anthropic](/providers/supported-providers/anthropic#auto-inject-cache-breakpoints),
[Bedrock](/providers/supported-providers/bedrock#cache-control),
[OpenAI](/providers/supported-providers/openai),
[Vertex](/providers/supported-providers/vertex),
[OpenRouter](/providers/supported-providers/openrouter), and
[Gemini](/providers/supported-providers/gemini).

***
