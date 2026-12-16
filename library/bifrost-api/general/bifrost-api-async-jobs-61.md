---
title: "Async Jobs: POST /v1/async/responses: request body (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Async Jobs: POST /v1/async/responses: request body (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-async-jobs.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-60.md
  - by-subject/bifrost-api/general/bifrost-api-async-jobs-62.md
---

# Async Jobs

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#async-jobs · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Async Jobs: POST /v1/async/responses: request body (cont. 1).

## POST /v1/async/responses: request body (cont. 1)

- access_programs: AccessPrograms. OpenAI trusted-access programs (Daybreak). On a request, selects the program the request runs under; it is forwarded only to OpenAI and dropped for every other provider. Members other than cyber, and a cyber that is not one of the listed values, are forwarded to OpenAI as sent, so a misspelled member is rejected with a 400 instead of silently running the model's default program. On a response, records the program that served the request; absent when OpenAI applied standard safeguards implicitly.
  - cyber: string. Cyber trusted-access program. Use the value OpenAI lists for the model.. One of: standard, daybreak_blue, daybreak_red
- background: boolean
- background_options: object. Options for a background response, forwarded to OpenAI. The 2h and 8h windows need background: true, standard processing and no streaming.
  - completion_window: string. How soon the response must complete. 2h and 8h select discounted background execution. One of: soonest, 2h, 8h
  - continuation_id: string. Caller-chosen ID that prioritizes related background requests
- conversation: one of: string, object
  - variant 2: object
    - id: string
- context_management: ContextManagement. Automatic context window management. The wire shape depends on the target provider: OpenAI-compatible providers accept an array of {type, compact_threshold} entries; Anthropic-compatible providers accept an object with an "edits" array (compact_20260112, clear_tool_uses_20250919, clear_thinking_20251015).
  - variant 1: array of object. OpenAI native shape — an array of context-management entries.
    - type: string. Entry type. Currently only "compaction" is supported.
    - compact_threshold: integer. Token threshold at which compaction should be triggered for this entry.
  - variant 2: object. Anthropic native shape — an object with an "edits" array.
    - edits: array of object
- include: array of string
- instructions: string
- max_output_tokens: integer

## POST /v1/async/responses: request body (cont. 2)

- max_tool_calls: integer
- metadata: object
- parallel_tool_calls: boolean
- previous_response_id: string
- prompt_cache_key: string
- prompt_cache_options: object. Request-wide prompt-caching options, forwarded to OpenAI gpt-5.6 and later; dropped for earlier models.
  - mode: string. One of: implicit, explicit
  - ttl: string. Minimum lifetime of every breakpoint the request writes. Bedrock and Bedrock Mantle accept only 30m; Bifrost drops any other value for them. One of: 30m, 12h
  - prewarm: boolean. Write the prompt cache without generating output
  - comparison_response_id: string. ID of an earlier response to compare against when diagnosing prompt cache reuse
- reasoning: object
  - effort: string. One of: none, minimal, low, medium, high, xhigh
  - generate_summary: string. Deprecated
  - summary: string. One of: auto, concise, detailed
  - max_tokens: integer
- safety_identifier: string
- service_tier: string
- stream_options: object
  - include_obfuscation: boolean
- store: boolean
- temperature: number
- text: object
  - format: object
    - type: string, required. One of: text, json_schema, json_object
    - name: string
    - schema: object
    - strict: boolean
  - verbosity: string. One of: low, medium, high
- top_logprobs: integer
- top_p: number
- tool_choice: one of: string, object
  - variant 2: object
    - type: string, required. One of: none, auto, any, required, function, allowed_tools, file_search, web_search_preview, computer_use_preview, code_interpreter, image_generation, mcp, custom
    - mode: string
    - name: string
    - server_label: string
    - tools: array of object
      - type: string, required. One of: function, mcp, image_generation
      - name: string
      - server_label: string
- tools: array of object
  - type: string, required. One of: function, file_search, computer_use_preview, web_search, web_fetch, mcp, code_interpreter, image_generation, local_shell, custom, web_search_preview, memory, tool_search
