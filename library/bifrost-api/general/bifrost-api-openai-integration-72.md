---
title: "OpenAI Integration: POST /openai/v1/decisions: request body (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: POST /openai/v1/decisions: request body (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-71.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-73.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: POST /openai/v1/decisions: request body (cont. 1).

## POST /openai/v1/decisions: request body (cont. 1)

- model: string, required. Model in provider/model format; a model without a provider prefix is OpenAI's
- input: one of: string, array of DecisionInputItem, required. A string of text, or a conversation of messages (with text, JSON, and image parts), function and custom tool calls, and their outputs
  - variant 2: array of DecisionInputItem
    - variant 1: DecisionInputMessage
      - type: string. Optional item type, as OpenAI's SDKs send it. One of: message
      - role: string, required
      - content: one of: string, array of DecisionInputPart, required. Text, or an array of parts
      - phase: string. An assistant message's phase. One of: commentary, final_answer
    - variant 2: DecisionFunctionCall
      - type: string, required. One of: function_call
      - call_id: string, required. The call's ID, which its output names
      - name: string, required
      - arguments: string, required. The call's arguments, as JSON text
      - namespace: string
      - id: string
      - status: string. One of: in_progress, completed, incomplete
    - variant 3: DecisionFunctionCallOutput
      - type: string, required. One of: function_call_output
      - call_id: string, required. The call this output answers
      - output: DecisionToolOutput, required. A tool's output, as text or as text and image parts
      - id: string
      - status: string. One of: in_progress, completed, incomplete
    - variant 4: DecisionCustomToolCall
      - type: string, required. One of: custom_tool_call
      - call_id: string, required. The call's ID, which its output names
      - name: string, required
      - input: string, required. The call's freeform input
      - namespace: string
      - id: string
      - status: string. One of: in_progress, completed, incomplete
    - variant 5: DecisionCustomToolCallOutput
      - type: string, required. One of: custom_tool_call_output
      - call_id: string, required. The call this output answers

## POST /openai/v1/decisions: request body (cont. 2)

      - output: DecisionToolOutput, required. A tool's output, as text or as text and image parts
      - id: string
      - status: string. One of: in_progress, completed, incomplete
- questions: array of OpenAIDecisionQuestion, required. Questions in the order asked. Answers follow the same order.
  - type: string, required. One of: predicate, choice, score
  - name: string
  - instructions: one of: string, array of DecisionInstructionPart, required. A string, or a list of text, image, and JSON parts that give the question its own images
    - variant 2: array of DecisionInstructionPart
      - variant 3: DecisionInputJSON. Structured evidence, read as JSON
  - choices: array of object. Choice only
    - value: one of: string, boolean, required
    - description: string
  - levels: array of object. Score only, in order
    - label: string, required
    - description: string
- safety_identifier: string or null. Stable end-user identifier, forwarded to OpenAI
- prompt_cache_key: string or null. Partitions prompt-cache reuse by a caller-chosen key, forwarded to OpenAI
- prompt_cache_options: DecisionPromptCacheOptions. Prompt-caching options, forwarded to OpenAI; other providers drop them.
  - mode: string. implicit (the default) adds a breakpoint at the end of the shared input; explicit uses only the parts marked with prompt_cache_breakpoint. One of: implicit, explicit
  - ttl: string. Minimum lifetime of every breakpoint the request writes. One of: 30m
- fallbacks: array of string. Bifrost fallback models in provider/model format; never sent upstream

## POST /openai/v1/decisions: responses

Response 200: Successful response

Content type: application/json. Schema: OpenAIDecisionResponse
OpenAI's Decision object, plus Bifrost's extra_fields as on the other OpenAI routes. Every model's answers are returned in this shape, and it carries no id. When raw responses are enabled and OpenAI served the request, OpenAI's own response body is returned instead, as on the other OpenAI routes.
