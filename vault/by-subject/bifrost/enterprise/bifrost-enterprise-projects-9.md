---
title: "Projects: Configuration (cont. 5)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/projects.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Projects: Configuration (cont. 5)."
relates_to: ["bifrost-enterprise-projects", "bifrost-enterprise-projects-8", "bifrost-enterprise-projects-10"]
---

# Projects

> Source: https://docs.getbifrost.ai/enterprise/projects.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Projects: Configuration (cont. 5).

## Configuration (cont. 5)

    For the full field reference and the reconciliation rules, see [config.json governance](/deployment-guides/config-json/governance#projects).
  </Tab>

  <Tab title="API">
    All routes require the `Projects` resource, with the operation implied by the method.

    | Method | Path | Permission |
    | - | - | - |
    | `GET` | `/api/governance/projects` | `Projects:View` |
    | `POST` | `/api/governance/projects` | `Projects:Create` |
    | `GET` | `/api/governance/projects/{project_id}` | `Projects:View` |
    | `PUT` | `/api/governance/projects/{project_id}` | `Projects:Update` |
    | `DELETE` | `/api/governance/projects/{project_id}` | `Projects:Delete` |
    | `GET` | `/api/governance/projects/{project_id}/members` | `Projects:View` |
    | `POST` | `/api/governance/projects/{project_id}/members` | `Projects:Create` |
    | `PUT` | `/api/governance/projects/{project_id}/members/{member_id}` | `Projects:Update` |
    | `DELETE` | `/api/governance/projects/{project_id}/members/{member_id}` | `Projects:Delete` |
    | `GET` | `/api/governance/users/{user_id}/projects` | `Projects:View` |

    ### Create a project

    `access_rule` is required. `membership_mode`, `accounting_mode` and `split_policy` default to `explicit`, `both` and `none`. Members are not accepted here; they are their own endpoint.

    ```bash theme={null}
    curl -X POST "$BIFROST_URL/api/governance/projects" \
      -H "Authorization: Bearer $TOKEN" \
      -H "Content-Type: application/json" \
      -d '{
        "name": "claude-eval",
        "description": "Q3 evaluation of Anthropic models",
        "access_rule": "union",
        "accounting_mode": "project_only",
        "split_policy": "equal",
        "calendar_aligned": true,
        "budgets": [{ "max_limit": 5000, "reset_duration": "1Q" }],
        "provider_configs": [
          { "provider_name": "anthropic", "all_models_allowed": true }
        ]
      }'
    ```

    ### List projects

## Configuration (cont. 6)

    ```bash theme={null}
    curl "$BIFROST_URL/api/governance/projects?search=eval&is_active=true&limit=25&offset=0" \
      -H "Authorization: Bearer $TOKEN"
    ```

    **Query parameters:**

    | Parameter | Type | Description |
    | - | - | - |
    | `limit` | integer | Page size, clamped to 100 |
    | `offset` | integer | Page offset; `page` is accepted as an alternative |
    | `search` | string | Matches name or description, case-insensitive |
    | `is_active` | boolean | Return only enabled or only disabled projects |

    ### Add members

    ```bash theme={null}
    curl -X POST "$BIFROST_URL/api/governance/projects/$PROJECT_ID/members" \
      -H "Authorization: Bearer $TOKEN" \
      -H "Content-Type: application/json" \
      -d '{ "members": [{ "user_id": "usr_abc" }, { "user_id": "usr_def" }] }'
    ```

    Under an equal split the response carries a `redivision_job_id`, because every member's slice of every cap is recalculated in the background.

    ### Cap one member

    Only under `split_policy: none`. The body is the member's **complete** statement of caps: a source it does not name loses its cap, and an empty body clears all of them.

    ```bash theme={null}
    curl -X PUT "$BIFROST_URL/api/governance/projects/$PROJECT_ID/members/$MEMBER_ID" \
      -H "Authorization: Bearer $TOKEN" \
      -H "Content-Type: application/json" \
      -d '{
        "budget_shares": [
          { "source_budget_id": "bdg_top", "share_value": 30, "share_type": "percent" }
        ],
        "rate_limit_shares": [
          { "source_rate_limit_id": "rl_top", "token_share": 50, "token_share_type": "percent" }
        ]
      }'
    ```

    ### Update a project
