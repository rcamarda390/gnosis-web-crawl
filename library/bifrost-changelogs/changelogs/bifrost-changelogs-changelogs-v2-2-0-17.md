---
title: "v2.2.0: 🐙 Closed GitHub Issues (cont. 15)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.0: 🐙 Closed GitHub Issues (cont. 15)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-16.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-18.md
---

# v2.2.0

> Source: https://docs.getbifrost.ai/changelogs/v2.2.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.0: 🐙 Closed GitHub Issues (cont. 15).

## 🐙 Closed GitHub Issues (cont. 15)

* fix: an abandoned non-streaming request, one whose caller context was already cancelled by the time the upstream finished, is billed and logged deterministically instead of about half the time. The worker's delivery select had two simultaneously ready cases, a send into a cap-1 channel and ctx.Done(), and Go picks uniformly among ready cases, so the terminal post-hooks that record billing and finalize the log row were skipped roughly 50% of the time. requestWorker now checks req.Context.Err() before the select on both the error and success paths and calls billAbandonedTerminal directly, keeping the 5-second timer guard inside the select for a caller that leaves between the check and the send
* fix: provider response headers are filtered by classifier, not only by a fixed map of 28 exact names, so a credential-named header outside that map is no longer re-served to the inference caller in the HTTP response and extra_fields.provider_response_headers. The extractors now also consult schemas.IsSensitiveHeader, which matches credential names by substring and suffix and already recognized cf-access-* and x-amzn-oidc-*; a fixed list cannot enumerate the space when network_config.extra_headers exists to carry custom authentication headers and some upstreams echo request headers back [@Atharva-Kanherkar](https://github.com/Atharva-Kanherkar)
* \[fix]: a plugin that returns an incomplete BifrostError whose nested Error field is nil no longer panics the request worker. The fallback decision helper nil-checks fallbackErr, guards access to Error.Type and reads the message through the nil-safe GetErrorString() helper, continuing to the next fallback when allowed; behaviour for cancelled requests and AllowFallbacks == false is unchanged [@Constantine3](https://github.com/Constantine3)

## 🐙 Closed GitHub Issues (cont. 16)

* \[fix]: clearCtxForFallback now clears BifrostContextKeyProviderResponseHeaders. Providers set that key from their own HTTP response before the status check so error paths can forward it, and when a fallback attempt failed pre-flight, key selection failing for the fallback provider, a plugin short-circuiting it, or the queue retiring, nothing overwrote the key and the primary's headers survived onto the fallback's error response. A client could receive a response attributed to provider B carrying provider A's Retry-After and x-ratelimit-remaining-*, and wait according to a limit belonging to a provider that never served the request [@Huang-404-Q](https://github.com/Huang-404-Q)
* \[fix]: untitled document blocks get unique names on the Bedrock Converse path. Every untitled block was named the literal document, and Converse rejects duplicate document names, so any request carrying two or more untitled documents failed unconditionally with ValidationException: Messages can't contain duplicate document names. A per-request namer threaded through the content-block conversion disambiguates with numeric suffixes (document, document-2, document-3) and suffixes explicitly titled documents only on an actual collision; the Responses input replay path gets the same treatment scoped to its content-block list [@Huang-404-Q](https://github.com/Huang-404-Q)
* \[fix]: BifrostResponsesStreamResponse.Item is omitempty, so Responses stream events that carry no item payload no longer serialize "item": null. Strict OpenAI Responses clients reject those as invalid stream frames, which broke streamed /v1/responses usage entirely; response.output_item.added and response.output_item.done still emit the item object [@ReStranger](https://github.com/ReStranger)
