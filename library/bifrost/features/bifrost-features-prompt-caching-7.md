---
title: "Auto Prompt Caching: Cost considerations"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/prompt-caching.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Auto Prompt Caching: Cost considerations."
relates_to:
  - by-subject/bifrost/features/bifrost-features-prompt-caching.md
  - by-subject/bifrost/features/bifrost-features-prompt-caching-6.md
---

# Auto Prompt Caching

> Source: https://docs.getbifrost.ai/features/prompt-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Auto Prompt Caching: Cost considerations.

## Cost considerations

Prompt caching is cheaper only when the cached prefix is read more often than it is
written. Cache reads are billed well below the fresh-input rate, but the turn that
writes the cache costs more than fresh input: on Anthropic, 1.25x for the default 5
minute TTL and 2x for the 1 hour TTL; on OpenAI gpt-5.6 and later, 1.25x for the
default 30 minute TTL and 2.5x for the 12 hour TTL. Bifrost bills Anthropic 1h writes at the
model's cache_creation_input_token_cost_above_1hr rate (with its _fast, _above_200k_tokens and
_above_100k_tokens variants), and OpenAI 12h writes at cache_creation_input_token_cost_above_12hr
(with its _priority, _flex, _ultrafast and _above_272k_tokens variants) when the request's
service tier or context length calls for them. If the matching long-TTL rate is not set, Bifrost falls
back to the ordinary cache-creation rate and understates the cost, so set it for every model that takes
1h or 12h writes. The base rate alone is not enough: a missing variant falls back to the base rate, so
also set the variants for the service tiers you use and for requests above the context tiers.

## Cost considerations (cont. 1)

* Agent loops replay the same prefix every turn, often dozens of times within a minute. This is the case the feature is built for and the savings are large.
* One-shot requests never read what they wrote. Injecting a marker there costs 25% to 100% more on the marked prefix for nothing in return. Leave auto_inject off on providers that only serve one-shot traffic, or use the header to opt those requests out.
* A 12 hour TTL (OpenAI Responses API, prompt_cache_breakpoint.ttl: "12h") keeps shared instructions and tools warm across a working day for persistent agents. Mark only the stable prefix with it and leave the conversation tail on the 30 minute default, since a 12h write costs twice a 30m one.
* Prewarming (OpenAI Responses API, gpt-5.6 and later, prompt_cache_options.prewarm: true) writes the cache without generating output, so the first real request already reads it. Bifrost forwards the flag as sent and bills the written tokens at the cache-write rate. The semantic cache skips prewarm requests entirely, neither answering nor storing them, so every prewarm reaches OpenAI. A prefix shorter than 1,024 tokens is never cached, so a shorter prewarm request writes nothing. On earlier models Bifrost drops prompt_cache_options, so the request runs as an ordinary generation, produces output, and is billed as one. With prompt_cache_options.mode: "explicit", only prompt_cache_breakpoint markers in the request are cached, so a prewarm request needs one (sent by you or added by auto-inject) or nothing is written.
* A 1 hour TTL survives long pauses between turns but doubles the write cost. Use it when turns are minutes apart, such as a human-in-the-loop workflow, and stay on the default when turns are seconds apart.

## Next steps

* [Semantic Caching](by-subject/bifrost/features/bifrost-features-semantic-caching.md) - Replay whole responses from Bifrost's own cache instead of calling the provider.
* [Request Options](by-subject/bifrost/providers/bifrost-providers-request-options.md) - Every per-request header and context key, including the prompt-cache override.
* [Anthropic](by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic.md) - Cache-control semantics for Claude, which injected markers follow.
* [Bedrock](by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md) - How markers become cachePoint blocks on Bedrock.
* [OpenAI](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md) - prompt_cache_breakpoint on the gpt-5.6 family.
