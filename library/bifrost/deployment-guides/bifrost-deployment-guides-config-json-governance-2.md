---
title: "Governance: Virtual Key Fields"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/governance.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Governance: Virtual Key Fields."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-governance.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-governance-3.md
---

# Governance

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/governance.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Governance: Virtual Key Fields.

## Virtual Key Fields

| Field | Required | Description |
| - | - | - |
| id | Yes | Unique virtual key ID (referenced by budgets / rate limits) |
| name | Yes | Human-readable name |
| value | No | The key token sent by clients (use env. prefix). Auto-generated if omitted |
| is_active | No | Default true. Set false to disable without deleting |
| team_id | No | Associate with a team (mutually exclusive with customer_id and business_unit_id) |
| customer_id | No | Associate with a customer |
| business_unit_id | No | Enterprise. Associate with a business unit (mutually exclusive with team_id and customer_id) |
| rate_limit_id | No | Attach a rate limit |
| calendar_aligned | No | Snap budget resets to day/week/month/year boundaries |
| allow_all_providers | No | Default false. When true, the key can use every provider, including ones added later. Listed provider_configs retain their per-provider model/key/budget/rate-limit rules. Providers without an entry get all models, all keys, and no per-provider limits |
| disable_content_logging | No | Tri-state. Omit to inherit client.disable_content_logging. true keeps this key's request and response content out of the log store (unless an allowed x-bf-disable-content-logging: false header re-enables it for one request) and out of observability connector export. false stores content for this key even when the client setting is true. A project the request is scoped to can override it. See [Content Logging](https://docs.getbifrost.ai/features/observability/content-logging.md) |
| provider_configs | No | Allowed provider/model/key combinations (empty = deny all, unless allow_all_providers is true) |

## Provider Config Fields

| Field | Required | Description |
| - | - | - |
| provider | Yes | Provider name (e.g. "openai") |
| allowed_models | No | Model allow-list. ["*"] = all models; [] = deny all; "regex:<pattern>" entries are RE2 patterns matched case-insensitively against the whole model name |
| blacklisted_models | No | Model deny-list, which wins over allowed_models. ["*"] = block all; [] or omission = block none; "regex:<pattern>" entries are RE2 patterns matched case-insensitively against the whole model name |
| key_ids | No | Provider key IDs allowed for this VK. ["*"] = all keys; [] or omission = deny all. Use each provider key's id value |
| weight | No | Load-balancing weight when multiple provider configs are present |
| rate_limit_id | No | Attach a per-provider-config rate limit |

## Budgets

Budgets cap cumulative spend (in USD) for an owning governance entity over a rolling window. The owner is declared on the budget:

```json theme={null}
{
  "governance": {
    "budgets": [
      {
        "id": "budget-team-ml-monthly",
        "max_limit": 500.00,
        "reset_duration": "1M",
        "team_id": "team-ml"
      }
    ]
  }
}
```

| Field | Required | Description |
| - | - | - |
| id | Yes | Unique budget ID |
| max_limit | Yes | Maximum spend in USD |
| reset_duration | Yes | Window length: "30s", "5m", "1h", "1d", "1w", "1M", "1Q", "1Y" |
| reset_config | No | Quarterly windows only. { "quarter_start_month": 4 } sets the first month of Q1. Values are integers from 1 through 12; omit the field for January. See [Quarterly budgets](https://docs.getbifrost.ai/features/governance/budget-and-limits.md#quarterly-budgets-and-fiscal-quarters) |
| team_id | No | Attach to a team. Set this on the budget; teams do not have budget_id |
| virtual_key_id | No | Attach to a virtual key |
| provider_config_id | No | Attach to a provider config ID |
| model_config_id | No | Attach to a model config ID |
| customer_id | No | Attach to a customer |

Set at most one owner field on a budget. A team can own multiple budgets with different reset durations.
