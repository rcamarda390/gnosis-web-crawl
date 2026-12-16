---
title: "Governance: DELETE /api/governance/teams/{team_id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: DELETE /api/governance/teams/{team_id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-47.md
  - by-subject/bifrost-api/general/bifrost-api-governance-49.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: DELETE /api/governance/teams/{team_id}.

## DELETE /api/governance/teams/{team_id}

Delete team

Deletes a team.

Operation ID: deleteTeam. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/governance/teams/{team_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| team_id | path | yes | string | Team ID |

### DELETE /api/governance/teams/{team_id}: responses

Response 200: Team deleted successfully

Content type: application/json. Schema: MessageResponse
Simple message response

- message: string

Response 404: Team not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/governance/virtual-keys

List virtual keys

Returns a list of all virtual keys with their configurations.

Pagination: with none of limit, offset, search, export, sort_by or a
filter parameter, the response holds every virtual key, including each key's value (see redact_values).
Any of those parameters switches to the paged path: one page of at most 100 keys,
25 by default, ordered by created_at ascending unless sort_by says otherwise. A
limit above 100 is clamped to 100 without an error, so ?limit=1000 returns the
oldest 100 keys. Read limit and total_count from the response and page with
offset until offset >= total_count. export=true raises the cap to 10,000 keys
per page and defaults limit to 10,000.

Metadata filters: add one metadata_<key>=<value> query parameter per metadata
key to match, where <key> is the metadata key itself (for example
?metadata_cost_center=cc-42&metadata_environment=prod). Only virtual keys whose
metadata has every given key set to exactly the given value are returned. A key that
is not 1-256 characters of letters, digits, '.', '_' and '-' is rejected with a 400.
These parameters have dynamic names, so they are described here rather than declared
as individual parameters.

Operation ID: listVirtualKeys. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/governance/virtual-keys: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| from_memory | query | no | boolean | If true, returns virtual keys from in-memory cache instead of database. Filtering, sorting and pagination parameters are not applied in this mode; combining it with user_id is rejected with a 400. Default: false |
| redact_values | query | no | boolean | If true, each virtual key's value is masked to its first and last 4 characters (for example `sk-b************************1234`). Works with every other parameter, including from_memory. Default: false |
| limit | query | no | integer | Page size, 0 to 100 (default 25). Values above 100 are clamped to 100 without an error, and 0 uses the default, so read limit back from the response. Page with offset until offset >= total_count. With export=true the bound is 10,000 and the default is 10,000. Default: 25 |
| offset | query | no | integer | Number of virtual keys to skip Default: 0 |
| search | query | no | string | Case-insensitive search across the virtual key name, its team name, its customer name, and its metadata keys and values. Enterprise additionally matches the name and email of the user the key is assigned to. |
| customer_id | query | no | string | Filter virtual keys by customer ID |
| team_id | query | no | string | Filter virtual keys by team ID |
| business_unit_id | query | no | string | Filter virtual keys by owning business unit ID. Combined with customer_id/team_id/user_id using OR. |
| user_id | query | no | string | Filter virtual keys by assigned user ID (enterprise only; matches no virtual keys on OSS builds). Combined with customer_id/team_id/business_unit_id using OR. |
