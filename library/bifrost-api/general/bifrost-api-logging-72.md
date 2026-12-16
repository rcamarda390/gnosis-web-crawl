---
title: "Logging: PUT /api/logs/user-agent-mappings/{id}: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: PUT /api/logs/user-agent-mappings/{id}: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-71.md
  - by-subject/bifrost-api/general/bifrost-api-logging-73.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: PUT /api/logs/user-agent-mappings/{id}: request body.

## PUT /api/logs/user-agent-mappings/{id}: request body

Required: yes.

Content type: application/json. Schema: object
A rule that maps matching User-Agent values to an app label. pattern and app are trimmed and must be non-empty. On update every field is replaced: an omitted logo is cleared and an omitted is_active becomes false.

- pattern: string, required. Value to match against the User-Agent; a Go regular expression when match_type is regex
- match_type: string, required. One of: contains, starts_with, exact, regex
- app: string, required. App label assigned to matching requests
- logo: string (byte). Base64-encoded logo image
- logo_mime: string. MIME type of logo, for example image/png
- is_active: boolean. Whether the rule is applied

## PUT /api/logs/user-agent-mappings/{id}: responses

Response 200: Mapping updated

Content type: application/json. Schema: object and object

- pattern: string, required. Value to match against the User-Agent; a Go regular expression when match_type is regex
- match_type: string, required. One of: contains, starts_with, exact, regex
- app: string, required. App label assigned to matching requests
- logo: string (byte). Base64-encoded logo image
- logo_mime: string. MIME type of logo, for example image/png
- is_active: boolean, required. Whether the rule is applied
- id: string (uuid), required
- created_at: string (date-time), required. Zero-valued in the update response, which echoes the submitted mapping
- updated_at: string (date-time), required

Response 400: Bad request. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/logs/user-agent-mappings/{id}

Delete a user agent mapping

Deletes a user agent mapping and stops applying it to new requests.

Operation ID: deleteUserAgentMapping. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/logs/user-agent-mappings/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | User agent mapping ID |

### DELETE /api/logs/user-agent-mappings/{id}: responses

Response 200: Mapping deleted

Content type: application/json. Schema: object

- success: boolean

Response 400: Bad request. Schema: BifrostError

Response 404: Resource not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/logs/{id}

Get a single log entry

Retrieves a single log entry by its ID.

Operation ID: getLogById. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/logs/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Log entry ID |
| timestamp | query | no | string (date-time) | The log entry's timestamp as returned by GET /api/logs, in RFC 3339 format. Optional: the ClickHouse log store uses it to look the entry up without scanning every partition, and still finds the entry by ID alone when the timestamp does not match. Other log stores ignore it. |
