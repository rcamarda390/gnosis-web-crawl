---
title: "Logging: GET /api/logs/{id}: responses (cont. 12)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/logs/{id}: responses (cont. 12)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-78.md
  - by-subject/bifrost-api/general/bifrost-api-logging-80.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/logs/{id}: responses (cont. 12).

## GET /api/logs/{id}: responses (cont. 12)

- is_passthrough: boolean. The request came through a passthrough route (/openai_passthrough, /anthropic_passthrough, /genai_passthrough, ...). Its object is the request type the route was inferred as (chat_completion, responses, embedding, ...), with the streaming variant for a streamed call (chat_completion_stream, responses_stream, text_completion_stream, ...), or passthrough / passthrough_stream when the route has no typed equivalent. Filtering objects=passthrough matches every passthrough row; objects=passthrough_stream matches the streamed ones.
- passthrough_request_body: string. Raw passthrough request body (for passthrough integration routes)
- passthrough_response_body: string. Raw passthrough response body (for passthrough integration routes)
- routing_engine_logs: object. Detailed logs from the routing engine decision process
- is_large_payload_request: boolean. Whether the request payload exceeded the large payload threshold
- is_large_payload_response: boolean. Whether the response payload exceeded the large payload threshold
- rerank_output: object. Rerank operation output
- video_generation_input: object. Video generation request input
- video_generation_output: object. Video generation response output
- video_retrieve_output: object. Video retrieve response output
- video_list_output: object. Video list response output
- video_delete_output: object. Video delete response output
- video_download_output: object. Video download response output
- list_models_output: object. List models response output

Response 400: Bad request. Schema: BifrostError

Response 404: Log not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/logs/{id}/trace

Get the causal trace of a request

Returns the causal chain behind one request: its retry attempts, its
complete fallback chain (every provider and model tried, in order, whether
each hop succeeded or failed and why), and each hop's guardrail and cache
decisions and latency breakdown.

Use it to explain why a specific request failed or behaved unexpectedly.
getLogById returns one row's content; this returns the causation around
it. The id can be the root request or any fallback hop: the full chain is
returned either way.

It explains one request. It cannot explain why an aggregate changed, such
as a spike in errors or a shift in latency; break the change down with
the rankings and histogram endpoints instead.

The chain is capped at 10 fallback hops, and each hop at 20 attempts,
guardrail decisions and log lines. When the chain is longer than the cap,
truncated_chain is true and final_status is omitted.

Operation ID: getLogTrace. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/logs/{id}/trace: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | ID of the request, or of any fallback hop in its chain |
