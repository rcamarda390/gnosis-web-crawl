---
title: "v2.3.0: ✨ Features (cont. 9)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: ✨ Features (cont. 9)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-5.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-7.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: ✨ Features (cont. 9).

## ✨ Features (cont. 9)

* Failure Classification and Smarter Key Rotation - Every failed attempt now gets a failure_class on the attempt trail (credential, quota, model_access, model_gone, region_blocked, rate_limit, transient, caller_fault, timeout, cancelled, unknown), read from provider error codes rather than status alone. Credential and quota failures hold a key out for every model; keys refused for the model, a retired model or a region block are rotated past, and permanent per-key failures walk the key pool even at max_retries: 0. Attempts Bifrost ends itself are recorded as timeout (504) or cancelled (499). Provider retry hints (Retry-After, retry-after-ms, Gemini RetryInfo) are exposed as extra_fields.retry_after_ms, clamped to 1s to 5m
* Time-to-First-Token Cutoff - Routing rule targets accept ttft_timeout_ms (1 to 300000). A streaming attempt that does not produce its first token in time is cut off and handed to the next fallback without cancelling the request; the last attempt is never cut off, and non-streaming requests are unaffected. A cut-off attempt fails with code ttft_timeout and status 504 on the attempt trail. The rule editor has a "Time to first token cutoff (ms)" field per target, also in Helm
* Requested Route in Routing Info - When a routing rule, load balancer or session router rewrites the model or provider, the caller's original route is returned as routing_info.requested_provider / requested_model and in the x-bifrost-routing-info-requested-provider and x-bifrost-routing-info-requested-model response headers
* Gateway Request ID Header - Every traced response now carries x-bifrost-request-id, the ID the request is logged under (GET /api/logs/{id}), next to x-bifrost-trace-id. Provider response headers whose names start with x-bifrost- are no longer forwarded to the caller

## ✨ Features (cont. 10)

* Deprecated Models Hidden from Browsing - GET /api/models without a query now leaves out deprecated models and their counts; with a query they are kept but sorted last. Pass include_deprecated=true to get them all
* Provider Objects Bound to the Creating Virtual Key - Files, batches, videos, containers (and container files) and cached contents created through a virtual key are now recorded in a new provider_objects table. Retrieve, content, delete, cancel, results and remix on another key's object return 404, list pages are narrowed to the caller's own objects, and indirect references (a batch on another key's input file, a container with file_ids, a request naming cached_content) are checked the same way under every id form the provider accepts. A failed ownership lookup returns 500 instead of an unchecked page, and id lists over 1000 no longer fail large list pages. A new Restrict Provider Objects to the Creating Virtual Key switch under Settings > Security (client.enforce_vk_object_ownership, default true, applied without a restart) turns the restriction off; creators are still recorded while it is off
* File-Based Batches Under Model-Restricted Virtual Keys - A batch defined by input_file_id or input_blob is now judged by what the provider actually runs. On OpenAI and Azure (and custom providers built on them), which run the models named inside the file, the virtual key must allow every model of the provider. On Gemini, Vertex and Bedrock the request model must be present and allowed. A batch create that sends a file or blob together with inline requests returns 400
