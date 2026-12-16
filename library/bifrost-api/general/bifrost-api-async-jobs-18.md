---
title: "Async Jobs: GET /v1/async/chat/completions/{job_id}: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Async Jobs: GET /v1/async/chat/completions/{job_id}: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-async-jobs.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-17.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-19.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Async Jobs: GET /v1/async/chat/completions/{job_id}: responses (cont. 4).

## GET /v1/async/chat/completions/{job_id}: responses (cont. 4)

    - fallback_attempts: array of object. Set when the primary and every fallback failed and the primary's error was returned: what became of each fallback, in chain order. A fallback refused before reaching its provider (for example by a virtual key that does not allow it) is only visible here.
      - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - model: string
      - status_code: integer
      - type: string
      - message: string
      - skipped: boolean. The fallback was never attempted (no provider config, or the request type has no fallback support)
    - mcp_auth_required: object. Set when a per-user MCP tool needs the caller to complete an inline auth flow
      - kind: string
      - mcp_client_id: string
      - mcp_client_name: string
      - message: string
      - authorize_url: string
      - session_id: string
      - subject_token_missing: boolean. token_exchange only. True when there was nothing to exchange, including when the caller's Bifrost sign-in has expired; message says which
      - exchange_error: string. token_exchange only. The identity provider's error code and description when it refused the exchange
    - billed_usage: BifrostLLMUsage. Token usage information
      - prompt_tokens: integer. Total input tokens including any prompt-cache tokens (read + write). Subtract prompt_tokens_details.cached_read_tokens and prompt_tokens_details.cached_write_tokens to get the non-cached portion.
      - prompt_tokens_details: ChatPromptTokensDetails
      - completion_tokens: integer. Number of output/completion tokens generated.

## GET /v1/async/chat/completions/{job_id}: responses (cont. 5)

      - completion_tokens_details: ChatCompletionTokensDetails
      - total_tokens: integer
      - tool_usage: object. Counts of provider-hosted (server-side) tool calls billed per call.
      - cost: BifrostCost. Cost breakdown for the request

Response 202: Job is still pending or processing

Content type: application/json. Schema: AsyncJobResponse
Response returned when creating or polling an async job

- (fields of AsyncJobResponse listed above)

Response 404: Job not found or expired. Schema: BifrostError

## POST /v1/async/completions

Create async text completion

Submits a text completion request for asynchronous execution. Returns a job ID immediately
with HTTP 202. Poll the corresponding GET endpoint with the job ID to retrieve the result.
Streaming is not supported for async requests.

Operation ID: createAsyncTextCompletion. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/async/completions: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| x-bf-async-job-result-ttl | header | no | integer | Time-to-live in seconds for the job result after completion. Defaults to 3600 (1 hour). After expiry, the job result is automatically cleaned up. Default: 3600 |
| x-bf-async-webhook | header | no | string | Name of a registered webhook endpoint to notify when this job reaches a terminal state (completed or failed). The endpoint must already exist and be enabled; otherwise the submission is rejected with HTTP 400. If the endpoint is not subscribed to the resulting event, the job still completes normally but no delivery is enqueued. When omitted, no webhook is sent for the job and results are retrieved by polling. See the Webhooks management API to register endpoints. |
