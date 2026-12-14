---
title: "Routing: Setting Provider/Model Routing"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routing: Setting Provider/Model Routing."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-routing.md
  - by-subject/bifrost/features/bifrost-features-governance-routing-2.md
  - by-subject/bifrost/features/bifrost-features-governance-routing-4.md
---

# Routing

> Source: https://docs.getbifrost.ai/features/governance/routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routing: Setting Provider/Model Routing.

## Setting Provider/Model Routing

> [tab] Web UI
>
> 1. Go to Virtual Keys
>
> 2. Create/Edit virtual key
>
>    Virtual Key Provider/Model Restrictions
>
> 3. In Provider Configurations section, add the provider you want to restrict the VK to
>
> 4. Allowed Models:
>    * Specify models: Enter specific models (e.g., ["gpt-4o", "gpt-4o-mini"]) to explicitly whitelist only those models
>    * ["*"]: Allow all models (uses the Model Catalog for validation).
>    * Leave blank: Deny all models (deny-by-default).
>
> 5. Optionally add a weight for this provider (numeric value for weighted load balancing, or leave blank to exclude from weighted routing while keeping the provider available for direct requests and fallbacks)
>
> 6. Click on the Save button

> [tab] API
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/governance/virtual-keys/{vk_id} \
>   -H "Content-Type: application/json" \
>   -d '{
>     "provider_configs": [
>       {
>         "provider": "openai",
>         "allowed_models": ["gpt-4o", "gpt-4o-mini"],
>         "key_ids": ["*"],
>         "weight": 0.2
>       },
>       {
>         "provider": "azure",
>         "allowed_models": ["gpt-4o"],
>         "key_ids": ["*"],
>         "weight": 0.8
>       }
>     ]
>   }'
> ```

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
>             "allowed_models": ["gpt-4o", "gpt-4o-mini"],
>             "key_ids": ["*"],
>             "weight": 0.2
>           },
>           {
>             "provider": "azure",
>             "allowed_models": ["gpt-4o"],
>             "key_ids": ["*"],
>             "weight": 0.8
>           }
>         ]
>       }
>     ]
>   }
> }
> ```

## API Key Restrictions

Virtual Keys can be restricted to use only specific provider API keys. When key restrictions are configured, the VK can only access those designated keys, providing fine-grained control over which API keys different users or applications can utilize.

How It Works:

* No Restrictions (key_ids: ["*"]): VK can use any available provider keys based on load balancing
* With Restrictions: VK limited to only the specified key IDs, regardless of other available keys
* All Blocked (key_ids: [] or field omitted): VK cannot use any provider keys (deny-by-default)

Example Scenario:

```
Available Provider Keys:
├── key-prod-001 → sk-prod-key... (Production OpenAI key)
├── key-dev-002  → sk-dev-key...  (Development OpenAI key)
└── key-test-003 → sk-test-key... (Testing OpenAI key)

Virtual Key Restrictions:
├── vk-prod-main
│   ├── Allowed Models: [gpt-4o]
│   └── Restricted Keys: [key-prod-001] ← ONLY production key
├── vk-dev-main
│   ├── Allowed Models: [gpt-4o-mini]
│   └── Restricted Keys: [key-dev-002, key-test-003] ← Dev + test keys
└── vk-unrestricted
    ├── Allowed Models: ["*"]  ← All models via catalog
    └── Restricted Keys: ["*"] ← Can use ANY available key
```

Request Behavior:

```bash theme={null}
# Production VK - will ONLY use key-prod-001
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "x-bf-vk: vk-prod-main" \
  -d '{"model": "gpt-4o", "messages": [{"role": "user", "content": "Hello!"}]}'

# Development VK - will load balance between key-dev-002 and key-test-003
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "x-bf-vk: vk-dev-main" \
  -d '{"model": "gpt-4o-mini", "messages": [{"role": "user", "content": "Hello!"}]}'

# VK with key_ids: ["*"] - can use any available OpenAI key
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "x-bf-vk: vk-unrestricted" \
  -d '{"model": "gpt-4o-mini", "messages": [{"role": "user", "content": "Hello!"}]}'
```

Setting API Key Restrictions:
