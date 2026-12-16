---
title: "OpenAI Integration: GET /openai/v1/responses/{response_id}: responses (cont. 10)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OpenAI Integration: GET /openai/v1/responses/{response_id}: responses (cont. 10)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-openai-integration.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-111.md
  - by-subject/bifrost-api/general/bifrost-api-openai-integration-113.md
---

# OpenAI Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#openai-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenAI Integration: GET /openai/v1/responses/{response_id}: responses (cont. 10).

## GET /openai/v1/responses/{response_id}: responses (cont. 10)

  - role: string. One of: assistant, user, system, developer
  - content: one of: string, array of object
    - variant 2: array of object
      - type: string, required. One of: input_text, input_image, input_file, input_audio, output_text, refusal, reasoning_text
      - file_id: string
      - text: string
      - signature: string
      - image_url: string
      - detail: string
      - file_data: string
      - file_url: string
      - filename: string
      - file_type: string
      - input_audio: object
      - annotations: array of object
      - logprobs: array of object
      - refusal: string
      - cache_control: CacheControl. Cache control settings for content blocks
  - call_id: string
  - name: string
  - arguments: string
  - output: one of: string, array of object, object. Tool call output. A plain string for function/custom/local-shell tool outputs, an array of content blocks for structured function tool outputs, or a computer-tool screenshot object for computer_call_output.
    - variant 2: array of object
      - type: string, required. One of: input_text, input_image, input_file, input_audio, output_text, refusal, reasoning_text
      - file_id: string
      - text: string
      - signature: string
      - image_url: string
      - detail: string
      - file_data: string
      - file_url: string
      - filename: string
      - file_type: string
      - input_audio: object
      - annotations: array of object
      - logprobs: array of object
      - refusal: string
      - cache_control: CacheControl. Cache control settings for content blocks
    - variant 3: object. Computer tool call output (computer_screenshot).
      - type: string. One of: computer_screenshot
      - file_id: string
      - image_url: string
  - async: boolean
  - action: object
  - error: one of: string, object
  - queries: array of string
  - results: array of object
  - summary: array of object
    - type: string, required. One of: summary_text

## GET /openai/v1/responses/{response_id}: responses (cont. 11)

    - text: string, required
  - encrypted_content: string
- content_index: integer
- item_id: string
- part: object
  - type: string, required. One of: input_text, input_image, input_file, input_audio, output_text, refusal, reasoning_text
  - file_id: string
  - text: string
  - signature: string
  - image_url: string
  - detail: string
  - file_data: string
  - file_url: string
  - filename: string
  - file_type: string
  - input_audio: object
    - format: string, required. One of: mp3, wav
    - data: string, required
  - annotations: array of object
    - type: string. One of: file_citation, url_citation, container_file_citation, file_path
    - index: integer
    - file_id: string
    - text: string
    - start_index: integer
    - end_index: integer
    - filename: string
    - title: string
    - url: string
    - container_id: string
  - logprobs: array of object
    - bytes: array of integer
    - logprob: number
    - token: string
    - top_logprobs: array of object
      - bytes: array of integer
      - logprob: number
      - token: string
  - refusal: string
  - cache_control: CacheControl. Cache control settings for content blocks
    - (fields of CacheControl listed above)
- delta: string
- signature: string
- logprobs: array of object
  - bytes: array of integer
  - logprob: number
  - token: string
  - top_logprobs: array of object
    - bytes: array of integer
    - logprob: number
    - token: string
- text: string
- refusal: string
- arguments: string
- partial_image_b64: string
- partial_image_index: integer
- annotation: object
  - type: string. One of: file_citation, url_citation, container_file_citation, file_path
  - index: integer
  - file_id: string
  - text: string
  - start_index: integer
  - end_index: integer
  - filename: string
  - title: string
  - url: string
  - container_id: string
- annotation_index: integer
- code: string
- message: string
- param: string
