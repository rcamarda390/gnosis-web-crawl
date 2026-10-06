---
title: "Auto Prompt Caching"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/prompt-caching.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Auto Prompt Caching."
relates_to: ["bifrost-features-prompt-caching-2"]
---

# Auto Prompt Caching

> Source: https://docs.getbifrost.ai/features/prompt-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Auto Prompt Caching.

> Automatically inject prompt-cache breakpoints for clients that send none, so agentic tools stop paying the cache-write rate on every turn.

<Note>
  Not to be confused with [semantic caching](/features/semantic-caching). Semantic caching is
  Bifrost replaying a **response** it has already seen, so the provider is never called.
  Prompt caching is the **provider** reusing the prefix of your request: the call still
  happens and is still billed, but cached input is much cheaper than fresh input. The two
  are independent and can both be on.
</Note>

## Overview

Providers such as Anthropic cache a prompt prefix only when the request marks where the
cacheable region ends, using a `cache_control` block on a message. Most SDKs let you add
that marker yourself, but agentic clients such as Codex send none at all. On Anthropic
models that means nothing is cached and every turn pays full price for a prompt that
barely changed. On providers that cache implicitly, the cached prefix slides onto the
newest message, so each turn writes a new cache entry and reads almost nothing back.

Bifrost can add the marker for the client. Turn on `prompt_cache.auto_inject` for a
provider and Bifrost marks the first cacheable content block of every request that
arrives without markers of its own. That block is the prefix an agent loop replays
verbatim each turn, so turn 1 writes the cache and turn 2 onward reads it.

**Key properties:**

* **Off by default** - a cache marker is a cost decision, and Bifrost never spends one the operator did not ask for.
* **Caller markers always win** - a request that already carries `cache_control` or `prompt_cache_breakpoint` is forwarded unchanged.
* **Capability gated** - a marker is only injected for models that can act on one. Implicit-caching providers are never sent a marker they would reject or ignore.
* **Per-provider** - configure it on each provider independently, from the provider config sheet, the management API, or `config.json`.
* **Overridable per request** - flip `auto_inject` for a single request with the `x-bf-prompt-cache-auto-inject` header.

***

## How it works

```mermaid theme={null}
graph LR
    A[Request arrives] --> B{Caller sent<br/>cache markers?}
    B -- Yes --> F[Forward unchanged]
    B -- No --> C{prompt_cache<br/>enabled on provider?}
    C -- No --> F
    C -- Yes --> D{Model supports<br/>explicit caching?}
    D -- No --> F
    D -- Yes --> E[Mark first cacheable block<br/>or configured injection points]
    E --> G[Provider translates marker<br/>cache_control / cachePoint / prompt_cache_breakpoint]
```

Injection runs on Chat Completions and Responses requests, including their streaming
variants, and on every SDK integration route that Bifrost converts into one of those
two shapes. A few rules govern what gets marked:

1. **First cacheable block.** With `auto_inject` alone, Bifrost walks the messages in order and marks the first text, image, or file block it finds. A message whose content is a plain string is promoted to a single text block so the marker has somewhere to sit. The promotion is deterministic, so the cached prefix stays byte-identical across turns.
2. **Caller markers win.** If any message already carries a marker, the request is left completely alone. Injection is a default for clients that say nothing, never an override of a client that spoke.
3. **At most four markers.** Anthropic rejects a request carrying more than four blocks with `cache_control`, and every other dialect derives from that ceiling. Injection stops at four rather than relying on a downstream clamp that would silently discard the earliest marker.
4. **Copy on write.** The request Bifrost holds is never mutated. The marker is added to a copy handed to the provider, so plugins, retries, and fallbacks never see a marker the caller did not send.
5. **Per attempt.** A fallback to a different provider re-evaluates injection against that provider's own `prompt_cache` config and model capabilities. It does not inherit the previous provider's decision.

***
