---
title: "Response Headers: Routing (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/response-headers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Response Headers: Routing (cont. 2)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-response-headers.md
---

# Response Headers

> Source: https://docs.getbifrost.ai/providers/response-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Response Headers: Routing (cont. 2).

## Routing (cont. 2)

x-bifrost-provider, x-bifrost-original-model and x-bifrost-resolved-model are still sent for older clients. They mirror the deprecated extra_fields.provider, original_model_requested and resolved_model_used fields; use the routing-info headers instead.

> [!NOTE]
>
> On a stream the headers are written before the first chunk. x-bifrost-upstream-latency-ms then covers only the time until the stream opened, and server-side-fallback-model is never sent.
>
> On /v1 error responses, x-bifrost-fallback-index and x-bifrost-upstream-latency-ms are not sent; the drop-in routes send both.

## Cache

When [semantic caching](by-subject/bifrost/features/bifrost-features-semantic-caching.md) looks a request up, the response carries x-bifrost-cache-* headers: whether it was a hit, the hit type, the similarity and the cache entry. See [its response headers](by-subject/bifrost/features/bifrost-features-semantic-caching.md) for the full list.

## Things to know

* Provider headers. A provider's own response headers are forwarded to the caller, except any x-bifrost-* header, so an upstream Bifrost gateway can never overwrite this gateway's values. The provider's values are kept in extra_fields.provider_response_headers.
* Browsers. Bifrost does not list these headers in Access-Control-Expose-Headers, so JavaScript in a browser calling the gateway from another origin cannot read them. Read them server side, or from the response body's extra_fields.
* Plugins. A plugin's HTTP transport hook can change or remove any of these headers before the response is sent.
