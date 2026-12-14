---
title: "Model Limits: Configuration (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/model-limits.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Model Limits: Configuration (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-model-limits.md
  - by-subject/bifrost/features/bifrost-features-governance-model-limits-3.md
---

# Model Limits

> Source: https://docs.getbifrost.ai/features/governance/model-limits.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Model Limits: Configuration (cont. 1).

## Configuration (cont. 1)

> [tab] API
>
> ### List model limits
>
> ```bash theme={null}
> curl "http://localhost:8080/api/governance/model-configs" \
>   -H "Content-Type: application/json"
> ```
>
> With filters:
>
> ```bash theme={null}
> curl "http://localhost:8080/api/governance/model-configs?scope=virtual_key&provider=openai&limit=25&offset=0&search=gpt" \
>   -H "Content-Type: application/json"
> ```
>
> Query parameters:
>
> | Parameter | Type | Description |
> | - | - | - |
> | limit | integer | Page size |
> | offset | integer | Page offset |
> | search | string | Filter by model name (case-insensitive) |
> | scope | string | Filter by scope. Accepts a comma-separated list, so user,access_profile returns both the limits set on a user directly and those that came from their access profiles — which is what the dashboard's User filter sends. Unknown values are ignored. |
> | provider | string | Filter by provider name |
> | from_memory | boolean | Read from in-memory cache (faster, may lag DB by one poll cycle) |
>
> Response:
>
> ```json theme={null}
> {
>   "model_configs": [
>     {
>       "id": "mc_abc123",
>       "model_name": "*",
>       "provider": "openai",
>       "scope": "global",
>       "scope_id": null,
>       "scope_name": null,
>       "calendar_aligned": false,
>       "budgets": [
>         {
>           "id": "b_xyz",
>           "max_limit": 500.00,
>           "current_usage": 42.10,
>           "reset_duration": "1M",
>           "last_reset": "2026-06-01T00:00:00Z"
>         }
>       ],
>       "rate_limit": null,
>       "created_at": "2026-05-01T10:00:00Z",
>       "updated_at": "2026-06-01T00:00:00Z"
>     }
>   ],
>   "total_count": 1
> }
> ```
>
> A limit Bifrost created from an access profile, rather than one you wrote yourself, also carries
> read-only source_* fields naming the profile it came from:
>
> ```json theme={null}
> {
>   "id": "mc_def456",
>   "model_name": "claude-opus-4-8",
>   "provider": "anthropic",
>   "scope": "access_profile",

## Configuration (cont. 2)

>   "scope_id": "uap_789",
>   "scope_name": "alice@example.com",
>   "source_type": "access_profile",
>   "source_id": "12",
>   "source_name": "Engineering"
> }
> ```
>
> ### Create a model limit
>
> ```bash theme={null}
> curl -X POST "http://localhost:8080/api/governance/model-configs" \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model_name": "gpt-4o",
>     "provider": "openai",
>     "scope": "global",
>     "budgets": [
>       { "max_limit": 200.00, "reset_duration": "1d" },
>       { "max_limit": 2000.00, "reset_duration": "1M" }
>     ],
>     "rate_limit": {
>       "request_max_limit": 1000,
>       "request_reset_duration": "1h"
>     }
>   }'
> ```
>
> Request fields:
>
> | Field | Type | Required | Description |
> | - | - | - | - |
> | model_name | string | Yes | Model name, or * for all models |
> | provider | string | No | Provider name; omit to cover all providers |
> | scope | string | No | global (default) or virtual_key. user returns 403 (retired); access_profile is system-generated and cannot be created here. |
> | scope_id | string | Conditional | Required when scope is not global |
> | budgets | array | No | One or more budget lines (each needs max_limit + reset_duration) |
> | rate_limit | object | No | Token and/or request rate limits |
>
> ### Update a model limit
>
> Send the full desired set of budgets — the server reconciles additions, updates, and removals. Send an empty budgets array to remove all budgets.
>
> ```bash theme={null}
> curl -X PUT "http://localhost:8080/api/governance/model-configs/{mc_id}" \
>   -H "Content-Type: application/json" \
>   -d '{
>     "budgets": [
>       { "max_limit": 300.00, "reset_duration": "1d" },
>       { "max_limit": 3000.00, "reset_duration": "1M" }
>     ]
>   }'
> ```
>
> ### Delete a model limit
>
> ```bash theme={null}
> curl -X DELETE "http://localhost:8080/api/governance/model-configs/{mc_id}"
> ```
