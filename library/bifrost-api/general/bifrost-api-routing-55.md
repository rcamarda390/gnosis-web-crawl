---
title: "Routing: POST /api/routing/model-routers/{router_id}/classify"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/routing/model-routers/{router_id}/classify."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-54.md
  - by-subject/bifrost-api/general/bifrost-api-routing-56.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/routing/model-routers/{router_id}/classify.

## POST /api/routing/model-routers/{router_id}/classify

Classify statements with a model router

Classifies up to 100 statements with one model router as it is served now, and returns the complexity tier each one gets. Each statement is classified as the latest user turn of a chat request, through the same input extraction, classifier, and fallback chain as live traffic.

Nothing is saved. No session tier is read or changed, and the statements are not captured for phrase suggestions. A router whose classifier is the decision model, or that falls back to the decision model or the LLM classifier, makes one model call per statement that reaches it, billed like any routing call.

Label statements with expected_tier to score a dataset: the summary then reports accuracy over the labelled statements and a confusion matrix. Send a larger dataset in pages of 100.

Operation ID: classifyWithModelRouter. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/routing/model-routers/{router_id}/classify: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| router_id | path | yes | string | Model router id. |

## POST /api/routing/model-routers/{router_id}/classify: request body

Required: yes.

Content type: application/json. Schema: object

- inputs: array of object, required
  - id: string. Your own identifier for the statement, echoed back in its result.
  - text: string, required. The statement, classified as the latest user turn. Blank or whitespace-only text is 400. At most 32 KiB together with previous_user_messages.
  - previous_user_messages: array of string. Earlier user turns, oldest first, for routers that read conversation history.
  - expected_tier: string. The tier the statement should get - SIMPLE, MEDIUM or COMPLEX, in any case. Labelled statements are scored in the summary. Blank, or only whitespace, leaves the statement unlabelled and out of the labelled counts; any other value is 400.

Example:

```json
{
  "inputs": [
    {
      "id": "row-1",
      "text": "what time is it in Tokyo?",
      "expected_tier": "SIMPLE"
    },
    {
      "id": "row-2",
      "text": "now add retries with exponential backoff to the upload client",
      "previous_user_messages": [
        "here is our S3 upload client in Go"
      ],
      "expected_tier": "MEDIUM"
    }
  ]
}
```

## POST /api/routing/model-routers/{router_id}/classify: responses

Response 200: One classification per statement, in input order, and a summary

Content type: application/json. Schema: object
