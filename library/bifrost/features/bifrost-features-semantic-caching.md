---
title: "Semantic Caching"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/semantic-caching.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Semantic Caching."
relates_to:
  - by-subject/bifrost/features/bifrost-features-semantic-caching-2.md
---

# Semantic Caching

> Source: https://docs.getbifrost.ai/features/semantic-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Semantic Caching.

> Cache AI responses with exact-match hashing and semantic similarity search. Cut costs and latency by replaying answers for identical or semantically similar requests.

> [!NOTE]
>
> Not to be confused with [prompt caching](by-subject/bifrost/features/bifrost-features-prompt-caching.md). Semantic caching is
> Bifrost replaying a response it has already seen, so the provider is never called.
> Prompt caching is the provider reusing the prefix of your request, so the call still
> happens and is still billed: cache reads are cheaper than fresh input, but the turn that
> writes the cache can cost more than fresh input (on Anthropic, 1.25x for a 5m TTL and 2x
> for 1h). They are independent and can both be on.

## Overview

Bifrost can cache LLM responses and replay them for repeated requests, avoiding a round-trip to the provider. It offers two complementary lookup paths:

* Direct (hash) matching — deterministic, exact-match replay. The request is normalized and hashed; an identical request is served instantly. No embeddings required.
* Semantic (similarity) matching — embedding-based lookup that serves a cached answer when a *new* request is close enough to a previous one, even if the wording differs.

Both paths can run together (direct first, semantic on miss), or you can run direct-only with no embedding provider at all.

> [!NOTE]
>
> In the Web UI this feature is labeled Local Cache (under Settings → Caching). "Semantic caching" refers to the embedding-based mode; "direct" mode is the embedding-free path. They are the same plugin (semantic_cache).

Key benefits:

* Cost reduction — skip paid LLM calls for repeated or similar prompts.
* Lower latency — sub-millisecond cache reads vs. multi-second provider calls.
* Two modes — exact-match deduplication (direct) or fuzzy similarity (semantic).
* Streaming support — streamed responses are cached and replayed chunk-by-chunk.

## How it works

```mermaid theme={null}
graph LR
    A[Request] --> B{Cache key present?}
    B -- No --> P[Skip cache, call provider]
    B -- Yes --> C[Direct hash lookup<br/>exact match, no threshold]
    C -- Exact hit --> R[Serve cached response]
    C -- Miss --> D{Semantic enabled?}
    D -- No --> P
    D -- Yes --> E[Embed + similarity search]
    E -- similarity >= threshold --> R
    E -- below threshold --> P
    P --> W[Store response async, TTL applied]
```

A few things that trip up first-time users — read these before configuring:

1. A cache key is mandatory. Caching only engages when a request carries a cache key (the x-bf-cache-key header, or the CacheKey context value in the Go SDK). Without one — and without a configured default_cache_key — the request bypasses the cache entirely. This is the single most common reason "nothing is being cached."
2. Direct runs before semantic. When both paths are enabled, a direct hash hit is served first; the semantic search only runs on a direct miss. You can narrow a request to one path with the x-bf-cache-type header.
3. Writes are asynchronous. On a cache miss, Bifrost returns the provider's response immediately and stores it in the background, so the *first* request never blocks on a cache write.
4. Entries persist across restarts. Cache entries live in your vector store with a per-entry expiry (expires_at). They are not purged when Bifrost shuts down — a restart keeps serving warm cache (see Cache lifecycle).
5. The cache runs before guardrails. In semantic mode, the request is embedded before any [guardrail](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) inspects it, so the embedding provider receives the request as the client sent it, including content a guardrail then redacts or blocks. Direct-only mode makes no embedding call.
