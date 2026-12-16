---
title: "Logging: GET /api/logs/user-agent-mappings"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/user-agent-mappings."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-70.md
  - by-subject/bifrost-api/general/bifrost-api-logging-72.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/user-agent-mappings.

## GET /api/logs/user-agent-mappings

List user agent mappings

Returns every custom rule that maps User-Agent values to an app label,
active or not, oldest first.

Operation ID: listUserAgentMappings. Auth: ManagementBearerAuth or BasicAuth.

### GET /api/logs/user-agent-mappings: responses

Response 200: Successful response

Content type: application/json. Schema: object

- mappings: array of object and object, required. Every mapping, active or not, oldest first
  - pattern: string, required. Value to match against the User-Agent; a Go regular expression when match_type is regex
  - match_type: string, required. One of: contains, starts_with, exact, regex
  - app: string, required. App label assigned to matching requests
  - logo: string (byte). Base64-encoded logo image
  - logo_mime: string. MIME type of logo, for example image/png
  - is_active: boolean, required. Whether the rule is applied
  - id: string (uuid), required
  - created_at: string (date-time), required. Zero-valued in the update response, which echoes the submitted mapping
  - updated_at: string (date-time), required

Response 500: Internal server error. Schema: BifrostError

## POST /api/logs/user-agent-mappings

Create a user agent mapping

Creates a rule that maps matching User-Agent values to an app label.
is_active decides whether the rule is applied; omitted, it is false and
the rule is stored inactive. The server assigns id and both timestamps.

Operation ID: createUserAgentMapping. Auth: ManagementBearerAuth or BasicAuth.

### POST /api/logs/user-agent-mappings: request body

Required: yes.

Content type: application/json. Schema: object
A rule that maps matching User-Agent values to an app label. pattern and app are trimmed and must be non-empty. On update every field is replaced: an omitted logo is cleared and an omitted is_active becomes false.

- pattern: string, required. Value to match against the User-Agent; a Go regular expression when match_type is regex
- match_type: string, required. One of: contains, starts_with, exact, regex
- app: string, required. App label assigned to matching requests
- logo: string (byte). Base64-encoded logo image
- logo_mime: string. MIME type of logo, for example image/png
- is_active: boolean. Whether the rule is applied

### POST /api/logs/user-agent-mappings: responses

Response 200: Mapping created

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

Response 500: Internal server error. Schema: BifrostError

## PUT /api/logs/user-agent-mappings/{id}

Update a user agent mapping

Replaces a user agent mapping. Every field is overwritten: an omitted
logo is cleared and an omitted is_active becomes false.

Operation ID: updateUserAgentMapping. Auth: ManagementBearerAuth or BasicAuth.

## PUT /api/logs/user-agent-mappings/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | User agent mapping ID |
