---
title: "Projects: Configuration (cont. 4)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/projects.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Projects: Configuration (cont. 4)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects-8.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects-10.md
---

# Projects

> Source: https://docs.getbifrost.ai/enterprise/projects.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Projects: Configuration (cont. 4).

## Configuration (cont. 4)

> [tab] API
>
> All routes require the Projects resource, with the operation implied by the method.
>
> | Method | Path | Permission |
> | - | - | - |
> | GET | /api/governance/projects | Projects:View |
> | POST | /api/governance/projects | Projects:Create |
> | GET | /api/governance/projects/{project_id} | Projects:View |
> | PUT | /api/governance/projects/{project_id} | Projects:Update |
> | DELETE | /api/governance/projects/{project_id} | Projects:Delete |
> | GET | /api/governance/projects/{project_id}/members | Projects:View |
> | POST | /api/governance/projects/{project_id}/members | Projects:Create |
> | PUT | /api/governance/projects/{project_id}/members/{member_id} | Projects:Update |
> | DELETE | /api/governance/projects/{project_id}/members/{member_id} | Projects:Delete |
> | GET | /api/governance/users/{user_id}/projects | Projects:View |
>
> ### Create a project
>
> access_rule is required. membership_mode, accounting_mode and split_policy default to explicit, both and none. disable_content_logging is unset by default, which inherits the caller's virtual key setting. Members are not accepted here; they are their own endpoint.
>
> ```bash theme={null}
> curl -X POST "$BIFROST_URL/api/governance/projects" \
>   -H "Authorization: Bearer $TOKEN" \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "claude-eval",
>     "description": "Q3 evaluation of Anthropic models",
>     "access_rule": "union",
>     "accounting_mode": "project_only",
>     "split_policy": "equal",
>     "calendar_aligned": true,
>     "budgets": [{ "max_limit": 5000, "reset_duration": "1Q" }],
>     "provider_configs": [
>       { "provider_name": "anthropic", "all_models_allowed": true }
>     ]
>   }'
> ```
>
> ### List projects
>
> ```bash theme={null}
> curl "$BIFROST_URL/api/governance/projects?search=eval&is_active=true&limit=25&offset=0" \
>   -H "Authorization: Bearer $TOKEN"
> ```
>
> Query parameters:
>
> | Parameter | Type | Description |
> | - | - | - |

## Configuration (cont. 5)

> | limit | integer | Page size, clamped to 100 |
> | offset | integer | Page offset; page is accepted as an alternative |
> | search | string | Matches name or description, case-insensitive |
> | is_active | boolean | Return only enabled or only disabled projects |
>
> ### Add members
>
> ```bash theme={null}
> curl -X POST "$BIFROST_URL/api/governance/projects/$PROJECT_ID/members" \
>   -H "Authorization: Bearer $TOKEN" \
>   -H "Content-Type: application/json" \
>   -d '{ "members": [{ "user_id": "usr_abc" }, { "user_id": "usr_def" }] }'
> ```
>
> Under an equal split the response carries a redivision_job_id, because every member's slice of every cap is recalculated in the background.
>
> ### Cap one member
>
> Only under split_policy: none. The body is the member's complete statement of caps: a source it does not name loses its cap, and an empty body clears all of them.
>
> ```bash theme={null}
> curl -X PUT "$BIFROST_URL/api/governance/projects/$PROJECT_ID/members/$MEMBER_ID" \
>   -H "Authorization: Bearer $TOKEN" \
>   -H "Content-Type: application/json" \
>   -d '{
>     "budget_shares": [
>       { "source_budget_id": "bdg_top", "share_value": 30, "share_type": "percent" }
>     ],
>     "rate_limit_shares": [
>       { "source_rate_limit_id": "rl_top", "token_share": 50, "token_share_type": "percent" }
>     ]
>   }'
> ```
>
> ### Update a project
>
> Every field is optional and read-then-patch: a field you omit is left alone, while an explicit null clears it. For disable_content_logging, null clears the project's decision back to inheriting the virtual key's. Child lists are matched by id, so restate the ids you read to update them and leave out the ones you want removed. Adding "reset_budget_usage": true clears recorded spend on the budgets the edit restates, along with each member's slice of them.
>
> ```bash theme={null}
> curl -X PUT "$BIFROST_URL/api/governance/projects/$PROJECT_ID" \
>   -H "Authorization: Bearer $TOKEN" \
