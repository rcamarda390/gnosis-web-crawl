---
title: "Warp: Configure Warp"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/warp.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Warp: Configure Warp."
relates_to:
  - by-subject/bifrost/features/bifrost-features-warp.md
  - by-subject/bifrost/features/bifrost-features-warp-3.md
---

# Warp

> Source: https://docs.getbifrost.ai/features/warp.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Warp: Configure Warp.

## Configure Warp

Warp's own settings are stored in the config store. Set them in the Web UI, through the API, or declare them in the warp section of config.json.

> [tab] Web UI
>
> Warp settings page
>
> 1. Go to Settings > Warp.
> 2. Under Models, choose the Default model: a Provider, a Model, and an API key. Any key load-balances across the provider's keys. Pin a specific key to keep Warp's spend separate from tenant traffic.
> 3. Optionally, click Add model to offer more models in the chat panel's model switcher.
> 4. Adjust Behavior and limits if needed (see Settings reference).
> 5. Under Conversation search, choose the Embedding provider, Embedding model, Embedding API key, and Embedding dimension. The dimension must match what the embedding model returns, for example 1536 for text-embedding-3-small. The field starts at 1536, so change it for any model that returns another size.
> 6. Turn on Enable Warp at the top of the page.
> 7. Click Save Changes.
>
> The Enable Warp switch is disabled until a vector store is connected. If every field is filled in but the switch is off, Warp stays hidden from the dashboard.

## Configure Warp (cont. 1)

> [tab] API
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/warp/config \
>   -H "Content-Type: application/json" \
>   -d '{
>     "enabled": true,
>     "provider": "anthropic",
>     "model": "claude-sonnet-5-5",
>     "api_key_id": "a1b2c3d4-warp-key",
>     "additional_models": [
>       { "provider": "openai", "model": "gpt-4o" }
>     ],
>     "max_iterations": 8,
>     "request_timeout_seconds": 120,
>     "history_retention_days": 30,
>     "system_prompt_suffix": "Our production virtual keys are prefixed with prod-.",
>     "embedding_provider": "openai",
>     "embedding_model": "text-embedding-3-small",
>     "embedding_dimension": 1536,
>     "log_vector_store_namespace": "BifrostWarpLogs",
>     "semantic_search_threshold": 0.5,
>     "semantic_search_limit": 10,
>     "topic_discovery_min_requests": 100
>   }'
> ```
>
> The response is the saved configuration, with a configured field that says whether Warp can answer.
>
> PUT replaces the configuration. The exceptions are the embedding, search, and topic fields (embedding_*, log_vector_store_namespace, semantic_search_*, topic_discovery_min_requests). If you omit one of those, Bifrost keeps its stored value. additional_models is replaced as a whole, so leaving it out removes every additional model.
>
> Read the current configuration with GET /api/warp/config.
