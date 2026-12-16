---
title: "Async Jobs: GET /v1/async/responses/{job_id}: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Async Jobs: GET /v1/async/responses/{job_id}: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-async-jobs.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-66.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Async Jobs: GET /v1/async/responses/{job_id}: responses (cont. 5).

## GET /v1/async/responses/{job_id}: responses (cont. 5)

      - completion_tokens_details: ChatCompletionTokensDetails
      - total_tokens: integer
      - tool_usage: object. Counts of provider-hosted (server-side) tool calls billed per call.
      - cost: BifrostCost. Cost breakdown for the request

Response 202: Job is still pending or processing

Content type: application/json. Schema: AsyncJobResponse
Response returned when creating or polling an async job

- (fields of AsyncJobResponse listed above)

Response 404: Job not found or expired. Schema: BifrostError
