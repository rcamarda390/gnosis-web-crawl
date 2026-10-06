---
title: "Semantic Caching: Recommended vector store for direct-only mode"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/semantic-caching.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Semantic Caching: Recommended vector store for direct-only mode."
relates_to: ["bifrost-features-semantic-caching", "bifrost-features-semantic-caching-5", "bifrost-features-semantic-caching-7"]
---

# Semantic Caching

> Source: https://docs.getbifrost.ai/features/semantic-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Semantic Caching: Recommended vector store for direct-only mode.

## Recommended vector store for direct-only mode

**Redis/Valkey-compatible stores** are recommended for direct-only mode. They don't require a vector for metadata-only entries, and all cache fields are indexed as TAG fields for fast exact-match lookups.

<Warning>
  **Qdrant, Pinecone, and Weaviate are not suitable for direct-only mode.** They require a vector for every entry; the plugin's zero-vector placeholder codepath needs an initialized embedding client, so storage fails when no provider is configured. Use Redis/Valkey for direct-only.
</Warning>

***

## Triggering the cache

<Warning>
  **A cache key is mandatory.** Caching only activates when a request carries a cache key. Without one (and without a configured `default_cache_key`), the request bypasses caching entirely.
</Warning>

The cache key is the **partition** every lookup and write is scoped to — it's part of the cache entry's identity alongside the model and provider. It exists for two reasons:

* **Isolation (no cross-talk).** Entries are only ever matched within the same key. A request under `tenant-A` can never be served a response cached under `tenant-B`, even if the prompts are identical. This prevents one user, tenant, or feature from leaking cached answers to another — the key is how you draw that boundary (per user, per session, per feature, per tenant, etc.).
* **Explicit opt-in.** Caching changes behavior — a response can be replayed instead of freshly generated. Requiring a key makes that a deliberate choice per request (or per deployment via `default_cache_key`), so you never accidentally serve a cached answer where you wanted a live one.

Pick a key granularity that matches how much you want to share: a coarse key (e.g. a feature name) maximizes hit rate across users; a fine key (e.g. a per-user or per-session ID) keeps caches private at the cost of fewer hits.

<Note>
  When a request carries a resolved virtual key, the effective cache partition is automatically
  scoped to that virtual key on top of whatever `x-bf-cache-key`/`default_cache_key` you set - two
  different virtual keys can never share a cache entry, even if they're configured with the exact
  same cache key. This applies with zero configuration; there's nothing to opt into. Requests
  without a virtual key (no governance/VK enforcement in use) are partitioned by cache key alone,
  same as before.
</Note>

<Tabs group="cache-triggering">
  <Tab title="HTTP API">
    Set the cache key in the `x-bf-cache-key` header:

## Triggering the cache (cont. 1)

    ```bash theme={null}
    # This request WILL be cached
    curl -H "x-bf-cache-key: session-123" ...

    # This request will NOT be cached (no header, no default_cache_key)
    curl ...
    ```
  </Tab>

  <Tab title="Go SDK">
    Set the cache key in the request context:

    ```go theme={null}
    // This request WILL be cached
    ctx = context.WithValue(ctx, semanticcache.CacheKey, "session-123")
    response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), request)

    // This request will NOT be cached (no context value)
    response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(context.Background(), schemas.NoDeadline), request)
    ```
  </Tab>
</Tabs>

***
