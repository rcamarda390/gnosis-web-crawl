---
title: "v2.3.0: 🐙 Closed GitHub Issues (cont. 9)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: 🐙 Closed GitHub Issues (cont. 9)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-31.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-33.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: 🐙 Closed GitHub Issues (cont. 9).

## 🐙 Closed GitHub Issues (cont. 9)

* fix: Responses to chat conversion maps output\_text to text on multi-part assistant turns (thanks [@shreyanshj10](https://github.com/shreyanshj10)!)
* fix: preserve cache\_control, citations, prompt\_cache\_breakpoint and cachePoint in deepCopyChatContentBlock (thanks [@Shashank2985](https://github.com/Shashank2985)!)
* fix: Anthropic-compatible responses report stop\_reason "stop\_sequence" with the matched stop\_sequence for Claude on Anthropic and Vertex, streaming and non-streaming (thanks [@jimseiwert](https://github.com/jimseiwert)!)
* fix: Anthropic error envelope always uses a documented error.type, mapped from google.rpc status names or the HTTP status when needed (thanks [@jimseiwert](https://github.com/jimseiwert)!)
* fix: Gemini/Vertex Responses conversion keeps function tools declared without input\_schema and orders function responses to match the preceding calls (thanks [@jimseiwert](https://github.com/jimseiwert)!)
* fix: chat streams converted from a Responses upstream send the assistant role exactly once, on the first chunk (thanks [@hmdsefi](https://github.com/hmdsefi)!)
* fix: preserve Mistral streaming text arrays and reject unsupported content blocks (thanks [@xujiantop-crypto](https://github.com/xujiantop-crypto)!)
* fix: map chat completion n to Gemini candidateCount (thanks [@axelray-dev](https://github.com/axelray-dev)!)
* fix: record output items before closing open items on Gemini streaming Responses when parts and finishReason share a frame (thanks [@wofiporia](https://github.com/wofiporia)!)
* fix: strip the Claude Code billing header again when an effort-only system message comes first, and restore it in place for Anthropic attempts [@akshaydeo](https://github.com/akshaydeo)
* fix: infer http status for stream errors and key-selection failures
* fix: skip catalog-inferred fallbacks on caller-fault errors; forward raw gemini logprobs

## 🐙 Closed GitHub Issues (cont. 10)

* fix: refuse aggregate model listing with a direct key, return the provider's error for a refused direct key, and bind no session key for direct keys
* fix: restore primary provider headers after exhausted fallbacks and name plugin-answered fallbacks in stream routing headers
* fix: apply the global proxy to providers without their own and honour multi-entry no\_proxy lists
* fix: route every provider egress stack, auth client and url fetch through proxy\_config, with https and ipv6 proxies
* fix: build passthrough urls that stay on the provider host
* fix: keep replicate file list pagination on the configured file endpoint
* fix: validate azure realtime endpoint before use and contain websocket session panics
* fix: fit output tokens and thinking budget per attempt after key selection
* fix: clamp max\_tokens and rewrite adaptive thinking for pre-adaptive claude models
* fix: send custom tools as function tools when the datasheet marks them unsupported
* fix: read default reasoning effort from the datasheet when deciding to strip sampling params
* fix: add opt-out capability for reasoning.summary
* fix: clear paired item ids when stripping rejected reasoning
* fix: downgrade json\_schema response\_format to json\_object on deepseek
* fix: keep gemini responses-path parity for json mode, native tools, candidateCount, logprobs and urlContextMetadata
* fix: normalize root schema compositions for claude tools on bedrock converse
* fix: per-model tool schema policy for kimi on chat and responses
* fix: carry anthropic mid-conversation tool changes through the responses representation
* fix: disable genai raw-body passthrough for non-google providers and model garden models on vertex
* fix: keep the vertex passthrough api version and poll veo operations in their own region
* fix: preserve safeguard\_results in streamed message\_delta
* fix: error on bedrock converse streams missing messageStop
* fix: emit cachePoint after cached document blocks on bedrock converse
