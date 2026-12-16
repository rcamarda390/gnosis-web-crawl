---
title: "GenAI Integration: DELETE /genai/v1beta/files/{file_id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#genai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use GenAI Integration: DELETE /genai/v1beta/files/{file_id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-genai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-genai-integration-3.md
  - by-subject/bifrost-api/general/bifrost-api-genai-integration-5.md
---

# GenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#genai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use GenAI Integration: DELETE /genai/v1beta/files/{file_id}.

## DELETE /genai/v1beta/files/{file_id}

Delete file (Gemini format)

Deletes a file in Google Gemini API format.

Operation ID: geminiDeleteFile. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### DELETE /genai/v1beta/files/{file_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| file_id | path | yes | string | File ID to delete |

### DELETE /genai/v1beta/files/{file_id}: responses

Response 200: Successful response (empty)

Content type: application/json. Schema: object
Empty response on successful deletion

Response 400: Bad request. Schema: GeminiError

Response 500: Internal server error. Schema: GeminiError

## POST /genai/v1beta/interactions

Create an interaction

Runs one turn of Google's Interactions API. On Gemini and Vertex the body is
forwarded to Google with three changes: the provider prefix is stripped from
model (or agent), the Bifrost-only fallbacks field is removed, and a streamed
request gets stream: true. Google's Interaction (or event stream when stream is
true) is returned unchanged. A provider/model prefix for another provider runs
the turn on that provider through the Responses API and renders the answer as an
Interaction; agent-only fields return 400 on that path, and on a Gemini or Vertex
request that lists a fallback outside Google's family.

Operation ID: genaiCreateInteraction. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### POST /genai/v1beta/interactions: request body

Required: yes.

Content type: application/json. Schema: one of: object, object

- model: string. Model to run, optionally with a provider prefix such as openai/gpt-4o-mini.
- agent: string. Agent to run instead of a model, such as deep-research-preview-04-2026. Gemini and Vertex only.
- input: string or object or array of object or null. A string, a content block or step, or a list of blocks and steps.
- system_instruction: string
- tools: array of object
- generation_config: object
- response_format: any. Output format, an object or a list of objects.
- previous_interaction_id: string. Id of a stored interaction to continue from.
- stream: boolean
- store: boolean
- background: boolean
- fallbacks: array of string. Bifrost extension. Models to try if this one fails.
- variant 1: object
  - model: string, required
- variant 2: object
  - agent: string, required

### POST /genai/v1beta/interactions: responses

Response 200: The Interaction, or an SSE stream of Interactions events when stream is true.

Content type: application/json. Schema: object
Content type: text/event-stream. Schema: string

Response 400: Bad request

Content type: application/json. Schema: object

## GET /genai/v1beta/interactions/{interaction_id}

Get an interaction

Reads a stored interaction. stream=true replays it as an SSE stream, resuming after last_event_id. Add provider for a run not created on Gemini.

Operation ID: genaiGetInteraction. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /genai/v1beta/interactions/{interaction_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| interaction_id | path | yes | string |  |
| stream | query | no | boolean |  |
| last_event_id | query | no | string |  |
| provider | query | no | string |  |

### GET /genai/v1beta/interactions/{interaction_id}: responses

Response 200: The Interaction, or an SSE stream when stream is true.

Content type: application/json. Schema: object
Content type: text/event-stream. Schema: string

## DELETE /genai/v1beta/interactions/{interaction_id}

Delete an interaction

Operation ID: genaiDeleteInteraction. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### DELETE /genai/v1beta/interactions/{interaction_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| interaction_id | path | yes | string |  |
| provider | query | no | string |  |

### DELETE /genai/v1beta/interactions/{interaction_id}: responses

Response 200: Deleted. The body is an empty object.

Content type: application/json. Schema: object
