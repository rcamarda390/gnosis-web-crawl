---
title: "OpenRouter: Prompt Caching"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/openrouter.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenRouter: Prompt Caching."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openrouter.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openrouter-3.md
---

# OpenRouter

> Source: https://docs.getbifrost.ai/providers/supported-providers/openrouter.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenRouter: Prompt Caching.

## Prompt Caching

Bifrost forwards Anthropic-style cache breakpoints to OpenRouter, but the two API
surfaces take them in different shapes. Bifrost translates automatically, so you
send cache_control either way.

Chat Completions accepts per-block cache_control directly, and Bifrost
passes it through unchanged:

```json theme={null}
{
  "messages": [{
    "role": "user",
    "content": [{
      "type": "text",
      "text": "<REUSABLE_PREFIX>",
      "cache_control": {"type": "ephemeral"}
    }]
  }]
}
```

Responses does not expose per-block cache_control. Bifrost converts each
marked input_text block into the prompt_cache_breakpoint that OpenRouter
turns back into an Anthropic breakpoint:

```json theme={null}
// You send
{"input": [{"role": "user", "content": [
  {"type": "input_text", "text": "<REUSABLE_PREFIX>",
   "cache_control": {"type": "ephemeral"}}
]}]}

// Bifrost sends to OpenRouter
{"input": [{"role": "user", "content": [
  {"type": "input_text", "text": "<REUSABLE_PREFIX>",
   "prompt_cache_breakpoint": {"mode": "explicit"}}
]}]}
```

> [!NOTE]
>
> Anthropic accepts at most four cache breakpoints per request and rejects a
> fifth outright. On the Responses path Bifrost limits only the markers it
> converts from cache_control, and only to the capacity your own
> prompt_cache_breakpoint values leave free. When it has to trim, it drops the
> earliest converted markers, because caching is cumulative and a later
> breakpoint anchors a longer prefix.
>
> Breakpoints you set yourself are never modified or dropped. If you supply four or
> more of them, Bifrost converts nothing further; if you supply more than four, they
> are forwarded as written and OpenRouter's upstream will reject the request.

## Prompt Caching (cont. 1)

> [!NOTE]
>
> A converted breakpoint carries no TTL. OpenRouter turns prompt_cache_breakpoint
> into a default Anthropic breakpoint, so {"type": "ephemeral", "ttl": "1h"}
> caches for the default 5 minutes on the Responses path. Use Chat Completions,
> which forwards cache_control verbatim, when you need the 1-hour TTL.
>
> Only "type": "ephemeral" is converted. It is the sole cache type Anthropic
> defines, so a cache_control carrying any other value is dropped rather than
> turned into a breakpoint.

Two markers have no Responses representation and are still dropped: cache_control
on tool definitions (OpenRouter documents no tool-level Responses breakpoint) and on
function_call_output blocks (a text-only output array is collapsed to a single
string before it reaches the wire). Put your breakpoints on input_text blocks.

Verify caching worked by reading cached_tokens in the response usage. A 200
alone does not mean the cache was hit.

Bifrost can also add the marker for clients that send none, which is what makes this
work for agentic tools that emit no cache directives at all. See
[Prompt caching](by-subject/bifrost/features/bifrost-features-prompt-caching.md).

See [OpenRouter prompt caching](https://openrouter.ai/docs/features/prompt-caching#anthropic-claude)
for the upstream contract.

## Filtered Parameters

Removed for OpenRouter compatibility:

* verbosity - Anthropic-specific
* store - Not supported
* service_tier - OpenAI-specific

prompt_cache_key is forwarded on the Responses path, and on Chat Completions
only when the model's datasheet marks it supported. Either way it is not a
caching switch: OpenRouter uses it as a sticky-routing key, so it does not enable
Anthropic prompt caching on its own. Use a cache breakpoint for that.

OpenRouter supports all standard OpenAI message types, tools, responses, and streaming formats. For details on message handling, tool conversion, responses, and streaming, refer to [OpenAI Chat Completions](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md).
