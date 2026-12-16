---
title: "v2.2.0: 🐞 Fixed (cont. 2)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.0: 🐞 Fixed (cont. 2)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-4.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-6.md
---

# v2.2.0

> Source: https://docs.getbifrost.ai/changelogs/v2.2.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.0: 🐞 Fixed (cont. 2).

## 🐞 Fixed (cont. 2)

* Dropped SSE Frames in raw_response - Role-only, finish-only and usage-only frames never entered the chunk-forwarding branch, so their bytes were discarded from the reconstructed raw_response, leaving the captured audit trail irreconcilable against a provider invoice since the usage frame carries the token counts Bifrost bills from. A pendingRawFrames buffer drains onto the next forwarded chunk or the synthetic terminal chunk, the Responses-over-Chat fallback no longer stamps one upstream frame onto every derived event, and delta.refusal and delta.annotations are forwarded instead of dropped entirely
* Bedrock Mantle Trailing Usage - Bedrock Mantle chat streaming no longer drops the usage-only chunk that arrives after finish_reason; ProviderSendsDoneMarker now treats bedrock_mantle and the legacy Mantle route under the bedrock key as sending [DONE], so streamed usage and cost are recorded
* Fallbacks Re-Ran the Primary for Image and Video Edits - Fallbacks for image edit, image variation and video edit requests now reach the configured fallback provider and model. prepareFallbackRequest had no arm for those three types, so the shallow copy kept the primary's sub-request pointer and the attempt was routed back to the primary while routing info, headers, the log row and the fallback_index metric label all reported it as a fallback. The helper now verifies the prepared request targets the fallback and skips it with a warning otherwise, so a future request type added without an arm fails loudly

## 🐞 Fixed (cont. 3)

* Provider Response Headers Leaked Across Fallbacks - clearCtxForFallback missed BifrostContextKeyProviderResponseHeaders. Providers set that key before the status check so error paths can forward it, and when a fallback failed pre-flight (key selection failed, a plugin short-circuited, the queue was retiring) nothing overwrote it, so the client received a response attributed to provider B carrying provider A's Retry-After and rate-limit headers (thanks [@Huang-404-Q](https://github.com/Huang-404-Q)!)
* Credential-Bearing Response Headers Forwarded - The provider-response extractors filtered only against a fixed map of 28 exact names, so any credential-named header outside it was re-served to the inference caller in both the HTTP response and extra_fields.provider_response_headers. The path now also consults schemas.IsSensitiveHeader, which recognizes credential names by substring and suffix and already knew about cf-access-* and x-amzn-oidc-*; a fixed list cannot enumerate the space when network_config.extra_headers exists to carry custom auth headers and some upstreams echo request headers back (thanks [@Atharva-Kanherkar](https://github.com/Atharva-Kanherkar)!)
* Nil Dereference on Incomplete Fallback Errors - A plugin returning a BifrostError whose nested Error field is nil crashed the request worker. Fallback processing now nil-checks the error and guards access to Error.Type, using the nil-safe GetErrorString() helper, and continues to the next fallback when allowed (thanks [@Constantine3](https://github.com/Constantine3)!)
