---
title: "Prompt Repository: DELETE /api/prompt-repo/versions/{id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#prompt-repository
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Prompt Repository: DELETE /api/prompt-repo/versions/{id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-prompt-repository.md
  - by-subject/bifrost-api/general/bifrost-api-prompt-repository-8.md
---

# Prompt Repository

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#prompt-repository · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Prompt Repository: DELETE /api/prompt-repo/versions/{id}.

## DELETE /api/prompt-repo/versions/{id}

Delete prompt version

Deletes a specific version.

Operation ID: deletePromptVersion. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/prompt-repo/versions/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | integer | Version ID |

### DELETE /api/prompt-repo/versions/{id}: responses

Response 200: Version deleted

Content type: application/json. Schema: MessageResponse
Simple message response

- message: string

Response 404: Version not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
