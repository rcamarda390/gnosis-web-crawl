---
title: "Relays: GET /api/relay-logs/{id}: responses (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Relays: GET /api/relay-logs/{id}: responses (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-relays.md
  - by-subject/bifrost-api/general/bifrost-api-relays-9.md
  - by-subject/bifrost-api/general/bifrost-api-relays-11.md
---

# Relays

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#relays · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Relays: GET /api/relay-logs/{id}: responses (cont. 2).

## GET /api/relay-logs/{id}: responses (cont. 2)

  - settled_by_request_id: string. The caller's status check that found the job finished; Bifrost's own poll then priced it.
  - settled_at: string (date-time)
- user_id: string
- user_name: string
- user_email: string, nullable. Email of the user the request was attributed to, recorded at request time. Set by enterprise governance for user sessions and for virtual keys assigned to a user.
- virtual_key_id: string
- virtual_key_name: string
- team_id: string
- team_name: string
- customer_id: string
- customer_name: string
- business_unit_id: string
- business_unit_name: string
- project_id: string
- project_name: string
- team_ids: array of string. Every team the call was attributed to, when the caller belongs to more than one.
- team_names: array of string
- customer_ids: array of string
- customer_names: array of string
- business_unit_ids: array of string
- business_unit_names: array of string
- session_id: string. Session identity resolved at ingress (x-bf-session-id), as on LLM and MCP log rows.
- user_agent: string. Raw HTTP User-Agent of the calling client.
- app: string. Client application detected from user_agent.
- client_ip: string, nullable. The caller's IP, taken from the leftmost X-Forwarded-For entry, else X-Real-IP, else the TCP peer address. The headers are sent by the caller and not verified. Recorded only when logs_store.capture_client_ip is true.
- request_id: string, required
- request_body: string
- response_body: string
- content_hidden: boolean, required. True when request and response content was not persisted for this call.
- plugin_logs: string. JSON-serialized plugin log entries grouped by plugin name.
- budget_ids: array of string
- rate_limit_ids: array of string
- request_headers: object, map of string to string
- response_headers: object, map of string to string
- error_details: BifrostError. Error response from Bifrost
  - event_id: string
  - type: string
  - is_bifrost_error: boolean
  - status_code: integer
  - error: ErrorField

## GET /api/relay-logs/{id}: responses (cont. 3)

    - type: string
    - code: string
    - message: string
    - param: string
    - event_id: string
  - extra_fields: BifrostErrorExtraFields
    - routing_info: RoutingInfo. Which provider, model and key handled the attempt that produced this response or error, and what the caller asked for. Also sent as x-bifrost-routing-info-* response headers.
      - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - model: string. Model sent to that provider
      - key: string. Name of the stored key used, never its ID or secret
      - resolved_key_alias: ResolvedKeyAlias. Set only when the requested model matched a model alias on the key
      - is_fallback: boolean. True when a fallback served the request or returned the error. Omitted when false.
      - primary_provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - primary_model: string. The primary attempt's model. Set only when a fallback ran.
