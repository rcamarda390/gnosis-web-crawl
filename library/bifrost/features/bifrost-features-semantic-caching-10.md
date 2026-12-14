---
title: "Semantic Caching: Lifecycle & Cleanup"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/semantic-caching.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Semantic Caching: Lifecycle & Cleanup."
relates_to:
  - by-subject/bifrost/features/bifrost-features-semantic-caching.md
  - by-subject/bifrost/features/bifrost-features-semantic-caching-9.md
  - by-subject/bifrost/features/bifrost-features-semantic-caching-11.md
---

# Semantic Caching

> Source: https://docs.getbifrost.ai/features/semantic-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Semantic Caching: Lifecycle & Cleanup.

## Lifecycle & Cleanup

* TTL expiration — every entry is stored with an expires_at timestamp. Expired entries are no longer served and are swept out over time.
* Entries persist across restarts — cache data lives in your vector store and is not purged when Bifrost shuts down. A restart resumes serving the existing (unexpired) cache. To wipe entries, use the cache-clear APIs or clear the namespace in your vector store directly.
* Namespace isolation — each vector_store_namespace is an independent cache pool. Use distinct namespaces to keep separate caches from colliding.

> [!WARNING]
>
> Changing dimension, provider, or embedding_model: a vector store namespace can hold vectors of one dimension only, and it is not recreated automatically when the dimension changes.
>
> Every vector store catches a dimension mismatch when the plugin loads: namespace creation fails with namespace ... already exists with dimension N but config requires M. At startup Bifrost does not come up until you resolve it. Through the plugins API or the UI, the save is refused with a 400, the previous configuration is kept, and the running cache keeps serving. Redis, Qdrant and Pinecone compare against the dimension the index or collection was created with; a Pinecone index has one dimension for all its namespaces, so a config at any other size is refused. Weaviate and the in-process store record no dimension, so they compare against a vector already stored, and an empty namespace accepts any size. Qdrant and Weaviate skip the check, and log that they did, when the lookup itself fails; Qdrant also skips it for collections with named vectors, which Bifrost never creates.
>
> Either way, before saving such a change:
>
> * point vector_store_namespace at a fresh name, or
> * drop the existing class/index in your vector store.

## Troubleshooting

> [accordion] Nothing is being cached
>
> Most common cause: no cache key. Caching only engages when a request sends x-bf-cache-key (or you've set a default_cache_key). Confirm the header is present, then check cache_debug on the response.

> [accordion] Two virtual keys or users never share entries
>
> Expected. Entries are scoped to the identity that wrote them, so the same cache key and prompt sent with a different virtual key, or by a different user, is a miss. To share entries across identities, set disable_identity_scoping: true or turn off Scope Cache by Identity in the UI.

> [accordion] The first request is always a miss
>
> Expected. The cache is populated *after* the first response is returned (writes are asynchronous). Send the same request again to see a hit.

> [accordion] Semantic hits stop and logs show "semantic search skipped"
>
> The embedding provider failed for those requests: an invalid or missing key, a rate limit, or a provider outage. The request itself still succeeds, and its response is still cached, so an exact repeat is served from cache; only similarity matches are lost until embeddings work again. The plugin records the failure as a warning in the request's plugin logs, visible on the log entry. On stores that require a vector per entry, the entry is stored under a fixed placeholder vector that never matches a similarity search.
>
> When the warning reads failed to search semantic cache, the embedding call worked and the vector store refused the search. The usual cause is a dimension that differs from the size the embedding model returns: Redis, Qdrant, Pinecone, and pgvector hold vectors of one fixed size and refuse any other. Set dimension to the size the model returns and point vector_store_namespace at a fresh name; on Pinecone, use an index created at that size (see the dimension-change warning).
