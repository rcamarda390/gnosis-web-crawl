---
title: "Migrating to v1.5.0: Complete Migration Checklist"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v1.5.0.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Migrating to v1.5.0: Complete Migration Checklist."
relates_to:
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0-8.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0-10.md
---

# Migrating to v1.5.0

> Source: https://docs.getbifrost.ai/migration-guides/v1.5.0.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Migrating to v1.5.0: Complete Migration Checklist.

## Complete Migration Checklist

1. Backup your database

Make a copy of your config store database before starting the upgrade.

2. Update provider key models in config.json

Replace "models": [] or missing models fields with "models": ["*"] on every provider key.

3. Add allowed\_models and key\_ids to every VK provider config

Add "allowed_models": ["*"] and "key_ids": ["*"] to every provider_configs entry (or list specific values). Rename any allowed_keys fields to key_ids.

4. Ensure every VK has at least one provider config

Any Virtual Key with "provider_configs": [] or no provider_configs will block all traffic.

5. Update tools\_to\_execute for MCP configs

Replace "tools_to_execute": [] with "tools_to_execute": ["*"]. Ensure every VK that needs MCP access has at least one mcp_configs entry.

6. Migrate budget to budgets on Virtual Keys

Update any API integration that creates or updates Virtual Keys or provider configs to use the budgets array instead of the singular budget object. Existing budgets are migrated automatically on startup.

7. Handle nullable weight in API consumers

Update any client code that processes weight to accept null in addition to numbers.

8. Fix invalid WhiteList values

Ensure no list mixes "*" with specific values (e.g., ["*", "gpt-4o"]) and no list has duplicate entries.

9. Migrate key management to dedicated endpoints

Stop sending keys in provider create/update payloads and stop reading keys from provider responses. Use /api/providers/{provider}/keys for all key operations.

10. Update compat plugin config

Replace enable_litellm_fallbacks with the appropriate combination of convert_text_to_chat, convert_chat_to_responses, and should_drop_params.

11. Migrate provider deployments to aliases

Move deployment mappings from provider-specific deployments fields into the top-level aliases field on each key. For Replicate, set use_deployments_endpoint: true if you were using the deployments endpoint.

12. Update Go SDK references to ExtraFields.ModelRequested

## Complete Migration Checklist (cont. 1)

Replace ExtraFields.ModelRequested with ExtraFields.OriginalModelRequested (and optionally read ExtraFields.ResolvedModelUsed). Update JSON consumers reading "model_requested" to use "original_model_requested" and "resolved_model_used".

13. Update Go SDK references to StreamAccumulatorResult.Model

Replace .Model with .RequestedModel (and optionally .ResolvedModel) on any StreamAccumulatorResult usage.

14. Handle empty selected\_key\_id on terminal retry failures

If your code reads selected_key_id / selected_key_name from the request context or log entries to attribute failed requests, add a null/empty check and fall back to attempt_trail for the full per-attempt key history.

15. Migrate direct-key callers off both surfaces

Remove allow_direct_keys from config.json and any PUT /api/config payloads. Audit HTTP callers that sent provider keys in Authorization / x-api-key / x-goog-api-key / x-bf-bedrock-* / x-bf-azure-endpoint headers — those keys are no longer forwarded. Audit Go SDK callers for any reference to schemas.BifrostContextKeyDirectKey — the constant is removed and code referencing it will not compile. Replace both flavours with a Bifrost-managed provider key, optionally pinned per request via BifrostContextKeyAPIKeyID / BifrostContextKeyAPIKeyName (Go SDK) or a virtual key (sk-bf-*, HTTP).

16. Switch semantic cache invalidation to cache IDs

Replace DELETE /api/cache/clear/{requestId} with DELETE /api/cache/clear/{cacheId}, and replace plugin.ClearCacheForRequestID(...) with plugin.ClearCacheForCacheID(...). Read the cache ID from extra_fields.cache_debug.cache_id on the response (now populated on misses too).

17. Remove cleanup\_on\_shutdown from semantic cache config

## Complete Migration Checklist (cont. 2)

Drop the cleanup_on_shutdown field from the semantic cache plugin config in config.json, Helm values, and any API payloads — it is no longer part of the schema. Cache data now always persists across restarts; use the cache clear endpoints or rotate vector_store_namespace to drop entries.
