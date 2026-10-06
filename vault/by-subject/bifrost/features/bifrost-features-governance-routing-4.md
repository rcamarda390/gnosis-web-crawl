---
title: "Routing: API Key Restrictions"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/routing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Routing: API Key Restrictions."
relates_to: ["bifrost-features-governance-routing", "bifrost-features-governance-routing-3", "bifrost-features-governance-routing-5"]
---

# Routing

> Source: https://docs.getbifrost.ai/features/governance/routing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Routing: API Key Restrictions.

## API Key Restrictions

Virtual Keys can be restricted to use only specific provider API keys. When key restrictions are configured, the VK can only access those designated keys, providing fine-grained control over which API keys different users or applications can utilize.

**How It Works:**

* **No Restrictions** (`key_ids: ["*"]`): VK can use any available provider keys based on load balancing
* **With Restrictions**: VK limited to only the specified key IDs, regardless of other available keys
* **All Blocked** (`key_ids: []` or field omitted): VK cannot use any provider keys (deny-by-default)

**Example Scenario:**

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

**Request Behavior:**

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

**Setting API Key Restrictions:**

## API Key Restrictions (cont. 1)

<Tabs group="api-key-restrictions">
  <Tab title="Web UI">
    1. Go to **Virtual Keys**

    2. Create/Edit virtual key

           <img src="https://mintcdn.com/bifrost/haPSvjWru9cl-Jd-/media/ui-virtual-key-keys-filter.png?fit=max&auto=format&n=haPSvjWru9cl-Jd-&q=85&s=2491cbe9d4926d35ff82a69f809e8de4" alt="Virtual Key API Key Restrictions" width="3492" height="2358" data-path="media/ui-virtual-key-keys-filter.png" />

    3. In **Allowed Keys** section, select the API key you want to restrict the VK to

    4. Click on the **Save** button
  </Tab>

  <Tab title="API">
    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/governance/virtual-keys/{vk_id} \
      -H "Content-Type: application/json" \
      -d '{
        "provider_configs": [
          {
            "provider": "openai",
            "allowed_models": ["*"],
            "key_ids": ["key-prod-001"]
          }
        ]
      }'
    ```

    `key_ids` is scoped to a provider config; it is not a top-level Virtual Key field. Send `["*"]` to allow every key for that provider, or a list of key IDs to restrict selection. An empty or omitted `key_ids` denies all keys.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "governance": {
        "virtual_keys": [
          {
            "id": "vk-prod-main",
            "provider_configs": [
              {
                "provider": "openai",
                "key_ids": [
                  "key-prod-001"
                ]
              }
            ]
          }
        ]
      }
    }
    ```
  </Tab>
</Tabs>

**Use Cases:**

* **Environment Separation** - Production VKs use production keys, dev VKs use dev keys
* **Cost Control** - Different teams use keys with different billing accounts
* **Access Control** - Restrict sensitive keys to specific VKs only
* **Compliance** - Ensure certain workloads only use compliant/audited keys

## API Key Restrictions (cont. 2)

<Note>The models restrictions applied on the keys of individual providers will always be applied and will work together with the provider/model or api key restrictions set on the virtual key.</Note>
