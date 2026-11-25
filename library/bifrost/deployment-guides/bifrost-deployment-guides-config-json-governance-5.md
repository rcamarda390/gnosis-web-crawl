---
title: "Governance: Customers & Teams"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/governance.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Governance: Customers & Teams."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-governance.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-governance-4.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-governance-6.md
---

# Governance

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/governance.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Governance: Customers & Teams.

## Customers & Teams

Define organizational entities and attach rate limits directly. Team budgets reference their owner through governance.budgets[].team_id:

```json theme={null}
{
  "governance": {
    "customers": [
      {
        "id": "customer-acme",
        "name": "Acme Corp",
        "budget_id": "budget-acme-monthly",
        "rate_limit_id": "rl-acme-hourly"
      }
    ],
    "teams": [
      {
        "id": "team-ml",
        "name": "ML Team",
        "customer_id": "customer-acme"
      }
    ],
    "budgets": [
      {
        "id": "budget-acme-monthly",
        "max_limit": 2000.00,
        "reset_duration": "1M"
      },
      {
        "id": "budget-team-ml",
        "max_limit": 500.00,
        "reset_duration": "1M",
        "team_id": "team-ml"
      }
    ]
  }
}
```

### Access profiles on teams, customers, and business units

> [!NOTE]
>
> Enterprise-only.

A team, customer, or business unit can hold one [access profile](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md) instead of budgets and a rate limit of its own. Name it with access_profile on the entity's entry; the profile itself is declared under the top-level access_profiles:

```json theme={null}
{
  "access_profiles": [
    { "name": "Engineering Baseline", "budgets": [{ "id": "budget-engineering-baseline", "max_limit": 500, "reset_duration": "1M" }] }
  ],
  "governance": {
    "customers": [{ "id": "customer-acme", "name": "Acme Corp", "access_profile": "Engineering Baseline" }],
    "teams": [{ "id": "team-ml", "name": "ML Team", "access_profile": "Engineering Baseline" }],
    "business_units": [{ "id": "bu-emea", "name": "EMEA", "access_profile": "Engineering Baseline" }]
  }
}
```

## Projects

Declare projects that requests opt into for access and accounting. A project composes with what the caller already holds, spends against its own budgets, the calling principal's, or both as accounting_mode directs, and can divide every budget and rate limit it holds equally between its members.

> [!NOTE]
>
> governance.projects is an enterprise capability. Members are added from the dashboard or the API: a project declared here starts with none, and membership cannot be declared in the file. The schema rejects a members key.

```json theme={null}
{
  "governance": {
    "projects": [
      {
        "name": "atlas",
        "description": "Atlas research",
        "access_rule": "union",
        "split_policy": "equal",
        "calendar_aligned": true,
        "budgets": [{ "max_limit": 1000.00, "reset_duration": "1M" }],
        "rate_limit": { "request_max_limit": 600, "request_reset_duration": "1m" },
        "provider_configs": [
          {
            "provider_name": "openai",
            "all_models_allowed": false,
            "allowed_models": ["gpt-4o", "gpt-4o-mini"],
            "budgets": [{ "max_limit": 400.00, "reset_duration": "1M" }],
            "model_budgets": [
              { "model_name": "gpt-4o", "budgets": [{ "max_limit": 100.00, "reset_duration": "1d" }] }
            ]
          }
        ],
        "mcp_configs": [{ "mcp_client_name": "github", "tools_to_execute": ["*"] }],
        "virtual_mcps": [{ "virtual_mcp_name": "Platform Tools" }]
      }
    ]
  }
}
```

Requests reference a project by name with the x-bf-project-name header.
