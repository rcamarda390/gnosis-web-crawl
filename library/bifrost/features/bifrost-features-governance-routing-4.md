---
title: "Routing: API Key Restrictions (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routing: API Key Restrictions (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-routing.md
  - by-subject/bifrost/features/bifrost-features-governance-routing-3.md
---

# Routing

> Source: https://docs.getbifrost.ai/features/governance/routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routing: API Key Restrictions (cont. 1).

## API Key Restrictions (cont. 1)

> [tab] Web UI
>
> 1. Go to Virtual Keys
>
> 2. Create/Edit virtual key
>
>    Virtual Key API Key Restrictions
>
> 3. In Allowed Keys section, select the API key you want to restrict the VK to
>
> 4. Click on the Save button

> [tab] API
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/governance/virtual-keys/{vk_id} \
>   -H "Content-Type: application/json" \
>   -d '{
>     "provider_configs": [
>       {
>         "provider": "openai",
>         "allowed_models": ["*"],
>         "key_ids": ["key-prod-001"]
>       }
>     ]
>   }'
> ```
>
> key_ids is scoped to a provider config; it is not a top-level Virtual Key field. Send ["*"] to allow every key for that provider, or a list of key IDs to restrict selection. An empty or omitted key_ids denies all keys.

> [tab] config.json
>
> ```json theme={null}
> {
>   "governance": {
>     "virtual_keys": [
>       {
>         "id": "vk-prod-main",
>         "provider_configs": [
>           {
>             "provider": "openai",
>             "key_ids": [
>               "key-prod-001"
>             ]
>           }
>         ]
>       }
>     ]
>   }
> }
> ```

Use Cases:

* Environment Separation - Production VKs use production keys, dev VKs use dev keys
* Cost Control - Different teams use keys with different billing accounts
* Access Control - Restrict sensitive keys to specific VKs only
* Compliance - Ensure certain workloads only use compliant/audited keys

> [!NOTE]
>
> The models restrictions applied on the keys of individual providers will always be applied and will work together with the provider/model or api key restrictions set on the virtual key.

## Troubleshooting

### Model Catalog Sync Failures

If you see warnings like this in your Bifrost logs during startup or provider updates:

```json theme={null}
{"level":"warn","time":"2026-01-13T14:18:53+05:30","message":"failed to list models for provider ollama: failed to execute HTTP request to provider API"}
```

What this means:

* Bifrost attempted to call the provider's list models API to populate the Model Catalog
* The request failed (network issue, provider unavailable, incorrect credentials, etc.)
* If your Virtual Key has allowed_models: [] (empty) for this provider, all models will be denied. Use ["*"] to allow all models.

How to fix:

1. Check that the provider is correctly configured and accessible
2. Verify network connectivity to the provider's API
3. Ensure API credentials are valid
4. Use allowed_models: ["*"] to allow all models, or specify an explicit list for critical providers
