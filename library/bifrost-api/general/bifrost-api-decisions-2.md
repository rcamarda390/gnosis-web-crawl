---
title: "Decisions: POST /v1/decisions: request body (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#decisions
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Decisions: POST /v1/decisions: request body (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-decisions.md
  - by-subject/bifrost-api/general/bifrost-api-decisions-3.md
---

# Decisions

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#decisions · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Decisions: POST /v1/decisions: request body (cont. 2).

## POST /v1/decisions: request body (cont. 2)

      - description: any. A string, or structured data
  - safety_identifier: string. Stable end-user identifier, forwarded to providers that accept one (OpenAI)
  - prompt_cache_key: string. Partitions prompt-cache reuse by a caller-chosen key. Forwarded to OpenAI; other providers drop it.
  - prompt_cache_options: DecisionPromptCacheOptions. Prompt-caching options, forwarded to OpenAI; other providers drop them.
    - mode: string. implicit (the default) adds a breakpoint at the end of the shared input; explicit uses only the parts marked with prompt_cache_breakpoint. One of: implicit, explicit
    - ttl: string. Minimum lifetime of every breakpoint the request writes. One of: 30m
  - fallbacks: array of string. Fallback models in provider/model format
- variant 2: DecisionMapFormRequest. Deprecated map form of the request, kept for existing callers. Answered with DecisionMapFormResponse.
  - model: string, required. Model in provider/model format
  - state: one of: string, object, array of any, required. State to evaluate. A plain string, or structured data (object or array).
  - questions: object, map of string to DecisionMapQuestion, required. Map of named questions. Question identifiers become answer field names.
    - kind: string, required. How the question is decided. noul yields a probability between 0 and 1, choice yields one option from the criteria, score yields a numeric rubric score including fractions, box yields the edges of a box around the instructions' subject in an image (Typesafe Jev 1.14).. One of: noul, choice, score, box
    - instructions: one of: string, object, array of any, required. Instructions for this question. A string, or structured data preserved losslessly.

## POST /v1/decisions: request body (cont. 3)

    - criteria: one of: object, map of string to string, array of string. Applicable criteria. Optional true/false descriptions for noul; a required map of option to description for choice (at most 255 options); a required ordered array of 2-10 level descriptions for score; none for box.
  - fallbacks: array of string. Fallback models in provider/model format
Content type: multipart/form-data. Schema: object, map of string to string (binary)

- request: string, required. The JSON request, as for application/json (not the map form), with each image part's name naming a file part of this request.

## POST /v1/decisions: responses

Response 200: Successful response

Content type: application/json. Schema: one of: DecisionResponse, DecisionMapFormResponse
