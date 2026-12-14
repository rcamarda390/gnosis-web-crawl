---
title: "Retries & Fallbacks: How failures are classified (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/retries-and-fallbacks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Retries & Fallbacks: How failures are classified (cont. 2)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks.md
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks-2.md
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks-4.md
---

# Retries & Fallbacks

> Source: https://docs.getbifrost.ai/features/retries-and-fallbacks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Retries & Fallbacks: How failures are classified (cont. 2).

## How failures are classified (cont. 2)

| failure_class | Meaning | Retry | Key rotation |
| - | - | - | - |
| region_blocked | The provider refuses the request's location: OpenAI 403 unsupported_country_region_territory, Gemini "User location is not supported" / "not available in your country", Anthropic on Bedrock "not allowed from unsupported countries". The block can be bound to the key rather than the gateway: Gemini refuses a free-tier project where a billed project is served from the same address, and Bedrock checks the account's billing address as well as the caller's, so the next key is tried. When the block is the gateway's own address (OpenAI checks only that), the walk ends with the provider's error after one refused call per key | Yes | Permanent, no backoff |
| rate_limit | Any other 429, or a rate-limit message pattern at any status other than 401/403 (a 5xx whose body says the limit was hit rotates, as it always has) | Yes | Rotate; key may be retried later in the request |
| transient | Network error, or 500/502/503/504/529 | Yes | No, same key |
| caller_fault | The request itself was refused: 400/409/413/415/422 with a provider error body and no rate-limit wording, or a 404 naming a request field (a file, a previous response). A 403 refused by a guardrail or moderation stays credential, since guardrails can be set per key or workspace and another key may serve the request | No | No |
| unknown | A 4xx with no signal Bifrost recognises, such as a bodyless or HTML 404 from a proxy or a wrong base URL | No | No |
| timeout | The attempt ran out of time: the provider did not answer within the request timeout, a stream produced no first token within its TTFT limit, or the request's own deadline passed. Recorded with status 504 and fail_reason request_timed_out (a stream cut by a TTFT limit keeps ttft_timeout). Fallbacks run after a provider or TTFT timeout; an expired request deadline ends the request, so no fallback runs | No | No |

## How failures are classified (cont. 3)

| failure_class | Meaning | Retry | Key rotation |
| - | - | - | - |
| cancelled | The caller cancelled the request or disconnected while the attempt was in flight. Recorded with status 499 and no fail_reason, since nothing was refused. Fallbacks do not run | No | No |

## Azure streaming errors before output

Azure Chat Completions and Responses streams can emit startup metadata before
reporting an error inside an HTTP 200 response. Bifrost buffers recognized
startup events so these errors can reach the existing retry and fallback logic.

* Chat Completions: empty-choice annotations, empty deltas, and assistant-role chunks.
* Responses: empty response.created, response.in_progress, response.queued,
  and ping events, plus empty assistant-message and output-text-part startup events.

For example, an annotation followed by an assistant-role chunk and a rate-limit
error can trigger recovery. The error does not need to occur at a particular
chunk number. Retry eligibility, retry budgets, and fallback permissions still apply.

When output arrives, Bifrost replays the successful attempt's buffered events in
order and continues streaming. Buffered events from failed attempts are discarded.
Text, reasoning, tool activity, other output, terminal results, and unrecognized
events end startup buffering. Errors after that boundary remain stream errors.
A content_filter finish reason remains a terminal response.

Buffering also ends when startup metadata reaches 64 chunks or 256 KiB of
serialized data. Existing request deadlines and stream idle timeouts still apply.
Raw streaming passthrough and Responses retrieval/resumption are excluded.

See Microsoft's [Azure streaming examples](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-streaming)
and [Responses event reference](https://learn.microsoft.com/en-us/rest/api/microsoft-foundry/azureopenai/responses).
