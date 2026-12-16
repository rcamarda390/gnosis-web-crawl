---
title: "Governance: GET /api/governance/rate-limits"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: GET /api/governance/rate-limits."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-37.md
  - by-subject/bifrost-api/general/bifrost-api-governance-39.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: GET /api/governance/rate-limits.

## GET /api/governance/rate-limits

List rate limits

Returns a list of all rate limits.

Operation ID: listRateLimits. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/governance/rate-limits: responses

Response 200: Successful response

Content type: application/json. Schema: ListRateLimitsResponse
List rate limits response

- rate_limits: array of RateLimit
  - id: string, required
  - token_max_limit: integer (int64)
  - token_reset_duration: string
  - token_current_usage: integer (int64), required
  - token_last_reset: string (date-time), required
  - request_max_limit: integer or null (int64)
  - request_reset_duration: string or null
  - request_current_usage: integer (int64), required
  - request_last_reset: string (date-time), required
  - config_hash: string or null, required
  - created_at: string (date-time), required
  - updated_at: string (date-time), required
- count: integer

Response 500: Internal server error. Schema: BifrostError

## GET /api/governance/teams

List teams

Returns a list of all teams.

Pagination: without limit, offset, search or sort_by, the response holds
every team. Any of the four switches to the paged path: one page of at most 100
teams, 25 by default, ordered by sort_by when it is set and by created_at
ascending otherwise. A limit above 100 is clamped to 100 without an error. Page
with offset until offset >= total_count.

Operation ID: listTeams. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/governance/teams: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| customer_id | query | no | string | Filter teams by customer ID |
| limit | query | no | integer | Page size, 0 to 100 (default 25). Values above 100 are clamped to 100 without an error, and 0 uses the default, so read limit back from the response. Page with offset until offset >= total_count. Default: 25 |
| offset | query | no | integer | Number of teams to skip Default: 0 |
| search | query | no | string | Case-insensitive substring match against the team name |
| sort_by | query | no | string | Field to sort by. member_count and customer_count need Enterprise. budget_used is the fullest budget's share of its limit plus any active override, budget_spent the most spent on one budget, budget_limit the largest limit with any active override, rate_limit_used the fuller of the token and request windows, and rate_limit_tokens / rate_limit_requests the tokens or requests used, and rate_limit_token_limit / rate_limit_request_limit the largest token or request limit. Usage sorts compare an access profile's limits when one governs the team, and rows with nothing to compare come last in either order. Each row still shows the team's own budgets and rate limit. One of: name, created_at, virtual_key_count, member_count, customer_count, budget_used, budget_spent, budget_limit, rate_limit_used, rate_limit_tokens, rate_limit_requests, rate_limit_token_limit, rate_limit_request_limit |
| order | query | no | string | Sort direction One of: asc, desc |

## GET /api/governance/teams: responses

Response 200: Successful response

Content type: application/json. Schema: ListTeamsResponse
List teams response
