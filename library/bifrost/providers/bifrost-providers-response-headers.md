---
title: "Response Headers"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/response-headers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Response Headers."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-response-headers-2.md
---

# Response Headers

> Source: https://docs.getbifrost.ai/providers/response-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Response Headers.

> Reference of the x-bifrost-* headers the gateway adds to inference responses: correlation IDs, which provider, model and key served the request, fallbacks, upstream latency and cache results.

The gateway adds x-bifrost-* headers to every inference response. They say which provider, model and key handled the request, whether a fallback served it, and how long the provider took. The same facts are in the response body's extra_fields, but the drop-in SDK routes (Anthropic, GenAI, Bedrock, Cohere) return the provider's own response shape with no extra_fields, so the headers are the only place to read them there.

The headers to send with a request, such as x-bf-vk, x-bf-api-key-id, x-bf-direct-key and x-bf-session-id, are covered in [Request Options](by-subject/bifrost/providers/bifrost-providers-request-options.md).

## Correlation

Sent on every inference response, including errors and requests refused before routing.

| Header | Value |
| - | - |
| x-bifrost-request-id | The x-request-id you sent, or a UUID Bifrost generated. It is also the ID of the request's log entry. |
| x-bifrost-trace-id | The trace ID, inherited from an incoming W3C traceparent or generated. |

See [Correlation response headers](by-subject/bifrost/providers/bifrost-providers-request-options.md) for how to use them with your log store.

## Routing

Sent on success and on errors, by /v1 and the drop-in routes alike, streams included. A header is left out when it has no value, and a true/false header is sent only when it is true. On an error, the headers describe the attempt whose error was returned. A request refused before routing, for example by governance, carries only the correlation headers, x-bifrost-request-type and the legacy headers below.

## Routing (cont. 1)

| Header | Sent when | Value |
| - | - | - |
| x-bifrost-routing-info-provider | Unless refused before routing | The provider that ran the attempt, for example openai. |
| x-bifrost-routing-info-model | Unless refused before routing | The model sent to that provider. |
| x-bifrost-routing-info-key | A stored key was used | The key's name, never its ID or secret. |
| x-bifrost-routing-info-requested-provider | The caller sent provider/model | The provider the caller asked for, before routing rules, load balancing or session affinity changed it. |
| x-bifrost-routing-info-requested-model | Unless refused before routing | The model the caller asked for, before anything changed it. |
| x-bifrost-routing-info-is-fallback | A fallback served the request, or returned the error | true |
| x-bifrost-routing-info-primary-provider | With is-fallback | The primary attempt's provider. |
| x-bifrost-routing-info-primary-model | With is-fallback | The primary attempt's model. |
| x-bifrost-fallback-index | A fallback served the request | Which fallback, counting from 1. Absent when the primary served. |
| x-bifrost-routing-info-alias-model-id | A [model alias](by-subject/bifrost/providers/bifrost-providers-aliasing-models.md) on the key matched | The model ID sent to the provider. |
| x-bifrost-routing-info-alias-model-name | The matched alias has a name | The alias's canonical model name. |
| x-bifrost-routing-info-alias-model-family | The matched alias sets a family | The model family. |
| x-bifrost-routing-info-server-side-fallback-model | Anthropic switched models inside one call (not on streams) | The model that answered. |
| x-bifrost-request-type | Always | The request type, for example chat_completion or chat_completion_stream. |
| x-bifrost-upstream-latency-ms | The request reached a provider | Time spent waiting on the provider in milliseconds, with three decimals, summed over every attempt, retry and fallback. |
