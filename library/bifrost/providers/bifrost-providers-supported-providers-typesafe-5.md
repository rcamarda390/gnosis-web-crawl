---
title: "TypeSafe: Request"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/typesafe.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use TypeSafe: Request."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe-4.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe-6.md
---

# TypeSafe

> Source: https://docs.getbifrost.ai/providers/supported-providers/typesafe.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use TypeSafe: Request.

## Request

| Bifrost field | Native field | Notes |
| - | - | - |
| model | model | typesafe/<id> (routing prefix stripped) |
| input (string) | state (string) | Sent unchanged |
| input (object) | state (object) | Sent unchanged |
| input (messages) | state (array of {role, content}) | Text parts only; an image part without an id is rejected with 400 for this attempt, so a fallback can serve it |
| input (one message: one input_text plus input_image parts with an id) | state and assets | The text, as a string, object, or array, is the state; each part becomes assets[id]: data as data_base64, with the format read from the bytes |
| input_image part with an id (other inputs) | assets[id] | Removed from the message state |
| input (null) | state: null | Forwarded (api.typesafe.ai answers 422) |
| questions[] | questions keyed by name | An unnamed question is sent as question_<position>; a repeated name is rejected with 400 |
| questions[].type | type | predicate → noul; choice, score, box unchanged |
| questions[].instructions | instructions | string, object, array (lossless); null or absent is forwarded |
| questions[].criteria | criteria | Predicate only: optional map with only "true" and "false" keys |
| questions[].choices | criteria map of option → description | A boolean value is keyed "true"/"false"; missing, empty, or more than 255 choices rejected with 400 |
| questions[].levels | criteria array of descriptions | A label other than the level's index is folded in ("label: description", or the label alone); the level count is checked upstream (TypeSafe accepts 2-10 and rejects other counts with its own error) |
| safety_identifier | - | Not sent; TypeSafe has no end-user identifier |
| fallbacks | - | Bifrost-only; consumed by fallback routing, never sent upstream |

## Request (cont. 1)

Descriptions may be a string, object, array, or null, and pass through to TypeSafe unchanged. The conversion path re-encodes JSON, so whitespace and object-key ordering can differ; raw-request passthrough bypasses conversion and preserves the original request bytes.

## Response

| Bifrost field | Built from native | Notes |
| - | - | - |
| model | model | Aliases resolve upstream: a jev-latest request reports the version it resolved to, such as jev-1.13.0 |
| answers[] | answers keyed by name | In question order; name as asked (absent for an unnamed question) |
| answers[].type | answers.<name>.type | noul → predicate |
| answers[].probability \| .choice \| .score | .noul \| .choice \| .score | A noul outside \[0,1] is rejected; a boolean choice answers with its boolean |
| answers[].probabilities | probabilities | Listed in choice or level order; score entries carry the level's label |
| answers[].box | .box | top, bottom, left, right |
| answers[].confidence, .legend | confidence, legend | When supplied |
| usage.prompt_tokens | usage.input_tokens | TypeSafe bills input tokens only |
| usage.completion_tokens | usage.output_tokens | Output rate is \$0 |
| usage.total_tokens | - | Computed: input + output |
| extra_fields | - | Bifrost-only: request type, routing info, latency, raw request/response capture |

Every requested question must produce an answer of its declared type; a missing answer, a type mismatch, or a missing value fails the request rather than returning partial results.

## Errors

| Upstream status | Meaning | Bifrost behavior |
| - | - | - |
| 400 | Request rejected upstream, including images (invalid format, dimensions, unreferenced asset) | Status and message preserved |
| 401 | Invalid or missing API key | Status and message preserved; key marked failed, other keys rotate in |
| 413 | Request over an image size limit | Status and message preserved |
| 422 | Request validation failed upstream | Status and validation detail preserved |
| 429 | Rate limited | Retried with backoff; keys rotate (per-key limit) |
| 529 | Service overloaded | Retried with backoff on the same key (capacity, not credential) |

Requests rejected by Bifrost's own validation (see tables above) return 400 with caller_invalid_request before any upstream call is made.
