---
title: "Governance: Virtual Keys (cont. 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/governance.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Governance: Virtual Keys (cont. 2)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-governance.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-governance-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-governance-4.md
---

# Governance

> Source: https://docs.getbifrost.ai/deployment-guides/helm/governance.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Governance: Virtual Keys (cont. 2).

## Virtual Keys (cont. 2)

provider_configs[].key_ids and provider_configs[].keys are both supported in Helm values. Prefer key_ids for parity with config.json (key_ids should contain provider key names).

| Field | Description |
| - | - |
| expires_at | RFC3339 expiry. Once passed, requests with the key are rejected |
| delete_after_expire | Delete the key once expires_at passes. Omit to follow bifrost.client.deleteExpiredVirtualKeys (default false); true or false overrides it for this key |
| disable_content_logging | Per-key override of bifrost.client.disableContentLogging. Omit to inherit; false forces content into the log store even when the client setting is true. A project's own disable_content_logging overrides it for requests scoped to that project |
| business_unit_id | Owning business unit. Mutually exclusive with team_id and customer_id |

To delete expired keys globally, set bifrost.client.deleteExpiredVirtualKeys: true (renders into client.delete_expired_virtual_keys). A daily job then removes every expired key except those with delete_after_expire: false.

To let a virtual key call an A2A agent, grant it from the agent side with bifrost.agents[].virtual_key_ids.

Use a virtual key in API calls:

```bash theme={null}
curl http://localhost:8080/v1/chat/completions \
  -H "x-bf-vk: vk-openai-prod-secret-token" \
  -H "Content-Type: application/json" \
  -d '{"model":"gpt-4o","messages":[{"role":"user","content":"Hello"}]}'
```

## Model Limits

Apply budgets and rate limits at the model level. Each entry is keyed on model_name (use "*" for all models), an optional provider, and a scope that determines who the limit applies to.

| Field | Default | Description |
| - | - | - |
| id | — | Unique identifier |
| model_name | — | Model name, or "*" to match all models |
| provider | *(all)* | Provider name; omit to cover all providers |
| scope | "global" | "global" (all traffic) or "virtual_key" (one VK) |
| scope_id | — | Required when scope is "virtual_key" — the virtual key ID |
| budget_id | — | References a governance.budgets entry |
| rate_limit_id | — | References a governance.rate_limits entry |

```yaml theme={null}
bifrost:
  governance:
    modelConfigs:
      # Global cap on a specific model across all traffic
      - id: "mc-gpt4o-global"
        model_name: "gpt-4o"
        provider: "openai"
        budget_id: "budget-production"
        rate_limit_id: "rate-limit-high"

      # Global provider-level budget (all models, all traffic, openai only)
      - id: "mc-openai-provider"
        model_name: "*"
        provider: "openai"
        budget_id: "budget-production"

      # VK-scoped top-level budget (all models, all providers, one VK)
      - id: "mc-vk-dev-toplevel"
        model_name: "*"
        scope: "virtual_key"
        scope_id: "vk-dev-all"
        budget_id: "budget-dev"

      # VK-scoped per-provider budget (all models, anthropic only, one VK)
      - id: "mc-vk-dev-anthropic"
        model_name: "*"
        provider: "anthropic"
        scope: "virtual_key"
        scope_id: "vk-dev-all"
        budget_id: "budget-testing"
        rate_limit_id: "rate-limit-standard"
```

## Provider Governance

Apply budgets and rate limits at the provider level:

```yaml theme={null}
bifrost:
  governance:
    providers:
      - name: "openai"
        budget_id: "budget-production"
        rate_limit_id: "rate-limit-high"
        send_back_raw_request: false
        send_back_raw_response: false

      - name: "anthropic"
        budget_id: "budget-production"
        rate_limit_id: "rate-limit-standard"
```
