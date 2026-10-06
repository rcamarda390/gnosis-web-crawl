---
title: "Semantic Caching: Lifecycle & Cleanup"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/semantic-caching.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Semantic Caching: Lifecycle & Cleanup."
relates_to: ["bifrost-features-semantic-caching", "bifrost-features-semantic-caching-8"]
---

# Semantic Caching

> Source: https://docs.getbifrost.ai/features/semantic-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Semantic Caching: Lifecycle & Cleanup.

## Lifecycle & Cleanup

* **TTL expiration** — every entry is stored with an `expires_at` timestamp. Expired entries are no longer served and are swept out over time.
* **Entries persist across restarts** — cache data lives in your vector store and is **not** purged when Bifrost shuts down. A restart resumes serving the existing (unexpired) cache. To wipe entries, use the [cache-clear APIs](#cache-management) or clear the namespace in your vector store directly.
* **Namespace isolation** — each `vector_store_namespace` is an independent cache pool. Use distinct namespaces to keep separate caches from colliding.

<Warning>
  **Changing `dimension`, `provider`, or `embedding_model`:** a vector store namespace can hold vectors of **one** dimension only, and it is **not** recreated automatically when the dimension changes.

  On **Redis** and **Qdrant**, a dimension mismatch is caught at startup: namespace creation fails with `namespace ... already exists with dimension N but config requires M`, and Bifrost does not come up until you resolve it. Qdrant skips the check in two cases — the collection uses named vectors (Bifrost only ever creates unnamed ones, so the collection was not created by Bifrost), or the collection-info lookup fails — and logs that it did. On the other backends, namespace creation is a no-op when the class/collection already exists, so a mismatch surfaces later — subsequent writes fail (size mismatch) and reads silently miss.

  Either way, before saving such a change:

  * point `vector_store_namespace` at a fresh name, **or**
  * drop the existing class/index in your vector store.
</Warning>

***

## Troubleshooting

<AccordionGroup>
  <Accordion title="Nothing is being cached">
    **Most common cause:** no cache key. Caching only engages when a request sends `x-bf-cache-key` (or you've set a `default_cache_key`). Confirm the header is present, then check `cache_debug` on the response.
  </Accordion>

  <Accordion title="The first request is always a miss">
    Expected. The cache is populated *after* the first response is returned (writes are asynchronous). Send the same request again to see a hit.
  </Accordion>

  <Accordion title="Semantic mode never hits">
    * Verify `dimension` exactly matches your embedding model's output size.
    * Lower the `threshold` (e.g. `0.8` → `0.75`) if genuinely-similar prompts aren't matching.
    * Check `cache_debug.similarity` on a miss to see how close you got.
  </Accordion>

  <Accordion title="Writes fail / reads silently miss after changing the model">
    You changed `dimension`/`provider`/`embedding_model` against an existing namespace. See the [dimension-change warning](#lifecycle--cleanup) — use a fresh namespace or drop the old class/index.
  </Accordion>

  <Accordion title="The &#x22;Direct + Semantic&#x22; tab is disabled in the UI">
    No embedding-capable provider is configured. Add one under **Providers** first; its keys are inherited automatically.
  </Accordion>

  <Accordion title="The &#x22;Enable Caching&#x22; toggle is disabled">
    No vector store is enabled. Configure and enable one in `config.json` (see [Prerequisites](#prerequisites)).
  </Accordion>

  <Accordion title="Direct-only mode fails to store entries">
    You're likely using Qdrant, Pinecone, or Weaviate, which require a vector per entry. Switch to Redis/Valkey for direct-only mode.
  </Accordion>
</AccordionGroup>

***

## Next steps

* **[Vector Store setup](/architecture/framework/vector-store)** — configure Weaviate, Redis/Valkey, Qdrant, or Pinecone.
* **[Plugins overview](/features/plugins)** — how Bifrost's plugin pipeline works.
* **[Providers](/providers)** — configure the embedding provider used for semantic mode.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
