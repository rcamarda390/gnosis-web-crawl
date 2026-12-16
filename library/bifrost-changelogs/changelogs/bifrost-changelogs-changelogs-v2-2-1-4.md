---
title: "v2.2.1: 🐙 Closed GitHub Issues (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.1: 🐙 Closed GitHub Issues (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1-3.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1-5.md
---

# v2.2.1

> Source: https://docs.getbifrost.ai/changelogs/v2.2.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.1: 🐙 Closed GitHub Issues (cont. 1).

## 🐙 Closed GitHub Issues (cont. 1)

* fix: POST /v1/realtime/client_secrets mints a Bifrost-issued ephemeral token instead of returning the provider's token (e.g. OpenAI ek_...) verbatim, which let a client connect to the provider directly and bypass governance, metering and attribution; virtual key credentials are validated before a realtime session is admitted, so a nonexistent VK can no longer open an upstream provider session
* fix: streaming chat chunks no longer emit empty reasoning/message fields on every content delta, which made clients render repeated empty thinking blocks
* fix: an abandoned non-streaming request no longer hangs its caller forever; the worker kept a ctx.Done() arm on an already-claimed delivery send, a regression from the #6972 delivery fix
* fix: caller-supplied s3:// file IDs and s3_bucket params on the Bedrock provider are validated with a DNS-compatible bucket regex before URL construction, closing an SSRF where a bucket like 127.0.0.1:PORT# steered the SigV4-signed request to a caller-chosen host
* fix: resource IDs (batch, file, video, container, response IDs and cached content names) are validated and escaped through a central EscapeResourceID helper before being interpolated into outbound URL paths, so IDs carrying ../, ?, #, percent-encoded bytes or control characters can no longer redirect requests to unintended upstream endpoints
* fix: an internally minted BillingNonce is mixed into the billing-idempotency key, which was previously (RequestID, AttemptNumber) alone; since x-request-id is caller-supplied, two unrelated requests sharing a forged ID collided on the key and the second was never charged
* fix: Bedrock service tier forwarding is gated on explicit model capability metadata (failing closed when none exists) on both Converse and Mantle paths, instead of sending whatever tier was requested and getting rejected by models that do not support it

## 🐙 Closed GitHub Issues (cont. 2)

* fix: root-level oneOf/anyOf/allOf in a custom tool's input_schema are normalized into a flat object schema before reaching Anthropic, which rejects composition keywords at the schema root but accepts them inside properties; unblocks tools like Codex's automation_update
* fix: speech stream chunks have a GenAI converter (ToGeminiSpeechStreamResponse), enabling streaming TTS through the /genai integration, and the streaming router returns a clean error instead of panicking when a stream converter is missing
* feat: SupportsPromptCacheBreakpoints model cap with a name-based fallback for OpenRouter, so prompt_cache_breakpoint is only forwarded to models that accept it
* fix: xAI completion_tokens folds reasoning_tokens into the total so prompt_tokens + completion_tokens = total_tokens holds, and streaming cost normalization preserves xAI's authoritative cost_in_usd_ticks through to the terminal usage chunk instead of falling back to catalog pricing
* fix: search_content_types on web_search tools is an OpenAI-specific extension and is now gated behind a per-provider capability check, so Bedrock and other OpenAI-compatible backends receive a clean web_search tool without the field
* fix: the diagnostics field Claude Code sends on every request is stripped for providers that reject it (Bedrock, Vertex, Azure return 400 diagnostics: Extra inputs are not permitted on the typed sanitizer path)
* fix: AWS Bedrock's flat error shape {"message": ..., "__type": ...} seeds the root-level message into BifrostError, so Bedrock errors served through the shared Anthropic/OpenAI handlers are logged with a human-readable reason
* \[fix]: the string-form container param is carried through the /v1/messages round trip instead of being silently dropped, so container reuse stops provisioning a fresh container (thanks [@AdityaPainuli](https://github.com/AdityaPainuli)!)
