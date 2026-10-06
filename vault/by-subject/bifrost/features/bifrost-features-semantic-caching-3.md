---
title: "Semantic Caching: Configuration"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/semantic-caching.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Semantic Caching: Configuration."
relates_to: ["bifrost-features-semantic-caching", "bifrost-features-semantic-caching-2", "bifrost-features-semantic-caching-4"]
---

# Semantic Caching

> Source: https://docs.getbifrost.ai/features/semantic-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Semantic Caching: Configuration.

## Configuration

<Tabs group="config-method">
  <Tab title="Web UI">
    <img src="https://mintcdn.com/bifrost/SMvW0KeHmyViG1cB/media/ui-semantic-cache-config.png?fit=max&auto=format&n=SMvW0KeHmyViG1cB&q=85&s=1914c71b8788fece5949f8da10198871" alt="Local Cache configuration page" width="4308" height="2628" data-path="media/ui-semantic-cache-config.png" />

    1. Configure and enable a **vector store** in `config.json` (see [Prerequisites](#prerequisites)). Without it, the toggle stays disabled.

    2. In the Bifrost UI, go to **Settings → Caching**. You'll see the **Local Cache** panel.

    3. Flip **Enable Caching** on. The plugin loads live — no server restart needed.

    4. Pick a **Cache Mode** using the tabs at the top of the panel:
       * **Direct only** — exact-match caching. No provider or embeddings. Cheapest path; ideal for stable, repeated prompts.
       * **Direct + Semantic** — adds vector similarity on top of direct matching. Requires an embedding-capable provider. (This tab is disabled until at least one embedding-capable provider is configured.)

    5. **For semantic mode**, fill in the embedding provider, model, and dimension that appear below the tabs:
       * **Configured Providers** — an embedding-capable provider already set up in Bifrost. Its API keys are inherited automatically.
       * **Embedding Model** — e.g. `text-embedding-3-small`.
       * **Dimension** — the vector size the model produces. **Must match the model exactly** (e.g. `1536` for `text-embedding-3-small`, `3072` for `text-embedding-3-large`, `768` for many Cohere/Voyage models).

    6. Tune **Cache Settings**, **Storage & Cache Key**, **Conversation Settings**, and **Cache Key Composition** (all explained in the [field reference](#field-reference) below).

    7. Click **Save Changes**. Config changes mutate the live plugin in place.

    8. Send a request with an `x-bf-cache-key` header to start caching (see [Triggering the cache](#triggering-the-cache)).
  </Tab>

## Configuration (cont. 1)

  <Tab title="API">
    The cache is the `semantic_cache` plugin, managed through the plugins API. The `config` object takes the same fields as the [field reference](#field-reference) below.

    **Create (enable) the plugin:**

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/plugins \
      -H "Content-Type: application/json" \
      -d '{
        "name": "semantic_cache",
        "enabled": true,
        "path": "",
        "config": {
          "provider": "openai",
          "embedding_model": "text-embedding-3-small",
          "dimension": 1536,
          "ttl": "5m",
          "threshold": 0.8,
          "conversation_history_threshold": 3,
          "exclude_system_prompt": false,
          "cache_by_model": true,
          "cache_by_provider": true,
          "vector_store_namespace": "BifrostSemanticCachePlugin",
          "default_cache_key": ""
        }
      }'
    ```

    **Update config or toggle on/off** (changes apply to the live plugin, no restart):

    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/plugins/semantic_cache \
      -H "Content-Type: application/json" \
      -d '{
        "enabled": true,
        "path": "",
        "config": { "ttl": "10m", "threshold": 0.85, "dimension": 1536, "provider": "openai", "embedding_model": "text-embedding-3-small" }
      }'
    ```

    **Read current config / disable:**

    ```bash theme={null}
    # Inspect the current plugin config and status
    curl http://localhost:8080/api/plugins/semantic_cache

    # Disable without deleting the saved config
    curl -X PUT http://localhost:8080/api/plugins/semantic_cache \
      -H "Content-Type: application/json" \
      -d '{ "enabled": false, "path": "", "config": { "dimension": 1 } }'
    ```
