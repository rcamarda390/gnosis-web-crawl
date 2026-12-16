---
title: "Providers: GET /api/providers: responses (cont. 5)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: GET /api/providers: responses (cont. 5)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-7.md
  - by-subject/bifrost-api/general/bifrost-api-providers-9.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: GET /api/providers: responses (cont. 5).

## GET /api/providers: responses (cont. 5)

      - responses: boolean
      - responses_stream: boolean
      - responses_retrieve: boolean
      - responses_delete: boolean
      - responses_cancel: boolean
      - responses_input_items: boolean
      - count_tokens: boolean
      - compaction: boolean
      - embedding: boolean
      - rerank: boolean
      - decisions: boolean. Decision requests via /v1/decisions. A typesafe or openai base serves them natively; other bases emulate them through the Responses API only when the compat plugin's convert_decision_to_responses is enabled, and otherwise return unsupported_operation
      - ocr: boolean
      - speech: boolean
      - speech_stream: boolean
      - transcription: boolean
      - transcription_stream: boolean
      - image_generation: boolean
      - image_generation_stream: boolean
      - image_edit: boolean
      - image_edit_stream: boolean
      - image_variation: boolean
      - video_generation: boolean
      - video_edit: boolean
      - video_retrieve: boolean
      - video_download: boolean
      - video_delete: boolean
      - video_list: boolean
      - video_remix: boolean
      - batch_create: boolean
      - batch_list: boolean
      - batch_retrieve: boolean
      - batch_cancel: boolean
      - batch_delete: boolean
      - batch_results: boolean
      - file_upload: boolean
      - file_list: boolean
      - file_retrieve: boolean
      - file_delete: boolean
      - file_content: boolean
      - container_create: boolean
      - container_list: boolean
      - container_retrieve: boolean
      - container_delete: boolean
      - container_file_create: boolean
      - container_file_list: boolean
      - container_file_retrieve: boolean
      - container_file_content: boolean
      - container_file_delete: boolean
      - passthrough: boolean
      - passthrough_stream: boolean
      - websocket_responses: boolean
      - realtime: boolean
      - live: boolean
      - cached_content_create: boolean

## GET /api/providers: responses (cont. 6)

      - cached_content_list: boolean
      - cached_content_retrieve: boolean
      - cached_content_update: boolean
      - cached_content_delete: boolean
    - request_path_overrides: object, map of string to string
  - openai_config: object. OpenAI-specific provider configuration
    - disable_store: boolean. When true, forces store=false on every outgoing OpenAI request. Default: false
  - prompt_cache: object. Synthesize prompt-cache breakpoints for requests that carry none. Off by default. Requests that already carry their own cache markers are never modified.
    - auto_inject: boolean. Mark the first cacheable content block, keeping the cached prefix stable across agent turns.
    - ttl: string. Lifetime for injected markers. Omit for the provider default.. One of: 1h
    - cache_control_injection_points: array of object. Target specific messages instead. When set, replaces auto_inject rather than adding to it.
      - location: string. One of: message
      - role: string. One of: system, developer, user, assistant
      - index: integer. Negative values count from the end, so -1 is the last message.
  - injected_tools: array of object. MCP tools injected into every chat and responses request served by this provider and executed server side when the model calls them. The client never sees the injected tool call, only the final answer. Names must be unique within a provider.
    - name: string, required. Tool name the model sees.
    - mcp_client_name: string, required. Name of the configured MCP client that provides the tool.
    - tool_name: string, required. Tool name as the MCP server exposes it, without the client prefix.
  - provider_status: string. Status of the provider. One of: active, error, deleted
  - status: string. Operational status (e.g., list_models_failed)
  - description: string. Error/status description
  - config_hash: string. Hash of config.json version, used for change detection
- total: integer

## GET /api/providers: responses (cont. 7)

Response 500: Internal server error. Schema: BifrostError
