---
title: "TypeSafe: Request"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/typesafe.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use TypeSafe: Request."
relates_to: ["bifrost-providers-supported-providers-typesafe", "bifrost-providers-supported-providers-typesafe-3"]
---

# TypeSafe

> Source: https://docs.getbifrost.ai/providers/supported-providers/typesafe.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use TypeSafe: Request.

## Request

| Bifrost field | Native field | Accepted shapes | Validation |
| - | - | - | - |
| `model` | `model` | `typesafe/<id>` (routing prefix stripped) | Must resolve to the typesafe provider |
| `state` | `state` | string, object, array (lossless) | Any other shape (number, boolean, null) rejected with 400 |
| `questions` | `questions` | Map of 1+ named questions | Empty map rejected with 400 |
| `questions.<name>.kind` | `questions.<name>.type` | `noul`, `choice`, `score` | Any other kind rejected with 400 |
| `questions.<name>.instructions` | `instructions` | string, object, array (lossless) | Required; other shapes rejected with 400 |
| `questions.<name>.criteria` | `criteria` | Kind-specific, see below | Kind-specific, see below |
| `fallbacks` | - | `["provider/model", ...]` | Bifrost-only; consumed by fallback routing, never sent upstream |

## Criteria by kind

| Kind | Bifrost / native shape (identical) | Validation |
| - | - | - |
| `noul` | Optional map with only `"true"` and `"false"` keys, string descriptions | Other keys or non-string descriptions rejected with 400 |
| `choice` | Required map of option → description (string) | Missing, empty, non-map, non-string descriptions, or more than 255 options rejected with 400 |
| `score` | Required ordered array of level descriptions | Fewer than 2 or more than 10 levels, or any non-string level, rejected with 400 |

In the converted request, validated criteria values pass through to TypeSafe unchanged - descriptions are never rewritten. The conversion path re-encodes JSON, so whitespace and object-key ordering can differ; raw-request passthrough bypasses conversion and preserves the original request bytes.

## Response

| Bifrost field | Built from native | Notes |
| - | - | - |
| `model` | `model` | Aliases resolve upstream: request `jev-latest`, response reports `jev-1.13.0` |
| `answers.<name>.kind` | `answers.<name>.type` | Identical vocabulary (`noul`/`choice`/`score`) |
| `answers.<name>.value` | `answers.<name>.noul` \| `.choice` \| `.score` | Unified value field: number in \[0,1] for noul (out-of-range provider values rejected), option string for choice, fractional rubric score for score |
| `answers.<name>.confidence` | `confidence` | Present on choice/score answers when supplied |
| `answers.<name>.probabilities` | `probabilities` | Distribution over options (choice) or level indices (score) |
| `answers.<name>.legend` | `legend` | Level index → description map for score answers |
| `usage.prompt_tokens` | `usage.input_tokens` | TypeSafe bills input tokens only |
| `usage.completion_tokens` | `usage.output_tokens` | Output rate is \$0 |
| `usage.total_tokens` | - | Computed: input + output |
| `extra_fields` | - | Bifrost-only: request type, routing info, latency, raw request/response capture |

Every requested question must produce an answer of its declared kind; a missing answer, a kind mismatch, or a missing value fails the request rather than returning partial results.

## Errors

| Upstream status | Meaning | Bifrost behavior |
| - | - | - |
| 401 | Invalid or missing API key | Status and message preserved; key marked failed, other keys rotate in |
| 422 | Request validation failed upstream | Status and validation detail preserved |
| 429 | Rate limited | Retried with backoff; keys rotate (per-key limit) |
| 529 | Service overloaded | Retried with backoff on the same key (capacity, not credential) |

Requests rejected by Bifrost's own validation (see tables above) return `400` with `caller_invalid_request` before any upstream call is made.
