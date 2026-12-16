---
title: "Logging: GET /api/mcp-logs/{id}: responses"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Logging: GET /api/mcp-logs/{id}: responses."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-logging.md
  - by-subject/bifrost-api/general/bifrost-api-logging-90.md
  - by-subject/bifrost-api/general/bifrost-api-logging-92.md
---

# Logging

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#logging · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Logging: GET /api/mcp-logs/{id}: responses.

## GET /api/mcp-logs/{id}: responses

Response 200: MCP tool log found

Content type: application/json. Schema: object
MCP tool execution log entry

- id: string. Unique identifier for the log entry
- llm_request_id: string. Links to the LLM request that triggered this tool call
- project_id: string, nullable. The governance project the tool call was scoped to, or null when it named none. Recorded on the row, but the MCP log queries cannot filter on it.
- project_name: string, nullable. The project's name as it stood when the tool call was served.
- timestamp: string (date-time). When the tool execution started
- tool_name: string. Name of the MCP tool that was executed
- server_label: string. Label of the MCP server that provided the tool
- virtual_key_id: string. ID of the virtual key used for this tool execution
- virtual_key_name: string. Name of the virtual key used for this tool execution
- user_email: string, nullable. Email of the user the request was attributed to, recorded at request time. Set by enterprise governance for user sessions and for virtual keys assigned to a user.
- client_ip: string, nullable. The caller's IP, taken from the leftmost X-Forwarded-For entry, else X-Real-IP, else the TCP peer address. The headers are sent by the caller and not verified. Recorded only when logs_store.capture_client_ip is true.
- arguments: object. Tool execution arguments
- result: object. Tool execution result
- error_details: BifrostError. Error response from Bifrost
  - event_id: string
  - type: string
  - is_bifrost_error: boolean
  - status_code: integer
  - error: ErrorField
    - type: string
    - code: string
    - message: string
    - param: string
    - event_id: string
  - extra_fields: BifrostErrorExtraFields
    - routing_info: RoutingInfo. Which provider, model and key handled the attempt that produced this response or error, and what the caller asked for. Also sent as x-bifrost-routing-info-* response headers.

## GET /api/mcp-logs/{id}: responses (cont. 1)

      - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - model: string. Model sent to that provider
      - key: string. Name of the stored key used, never its ID or secret
      - resolved_key_alias: ResolvedKeyAlias. Set only when the requested model matched a model alias on the key
      - is_fallback: boolean. True when a fallback served the request or returned the error. Omitted when false.
      - primary_provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - primary_model: string. The primary attempt's model. Set only when a fallback ran.
      - requested_provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
      - requested_model: string. Model the caller asked for, before anything changed it
