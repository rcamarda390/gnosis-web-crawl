---
title: "v2.3.0: 🐞 Fixed (cont. 5)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: 🐞 Fixed (cont. 5)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-17.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-19.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: 🐞 Fixed (cont. 5).

## 🐞 Fixed (cont. 5)

* Encrypted Reasoning Retry Clears Paired Item IDs - When an upstream rejects replayed encrypted_content, the strip-and-retry now also clears the item id on messages, function, custom tool, web search, computer and MCP calls paired with the removed reasoning, so the retry succeeds instead of failing with Item 'fc_..' ... without its required 'reasoning' item or 404 Item with id 'rs_..' not found (seen from Warp on gpt-5.6-luna and load-balanced Azure keys)
* Stream Errors Get a Real HTTP Status - Mid-stream SSE errors on OpenAI-family chat, text, speech, transcription and image paths now carry 429 for rate limits and quota, 400 for context-length errors and 502 otherwise, Anthropic stream errors map their type (including 529 overloaded_error), unparseable Gemini stream errors get 502, and unexpected key-selection failures return 500 bifrost_internal. These were all reported as 400, which hid them from 5xx dashboards and stopped key rotation
* OpenAI Responses Mid-Stream Errors Typed - A provider error after a stream has started on /openai/v1/responses and the litellm, langchain, pydanticai and Azure deployment copies is now sent as event: error, as the OpenAI SDKs expect
* Bedrock Incomplete Converse Streams - A Converse stream that ends without messageStop now returns a 502 error with the event count and last event type instead of a silent success, with any billed usage attached
* Truncated Content-Length Streams - Streams whose body ends before the declared Content-Length are now reported as errors instead of completing silently, and the incomplete connection is discarded (thanks [@Constantine3](https://github.com/Constantine3)!)
* Replicate File List Cursor - The after cursor on GET /v1/files for Replicate is no longer used as the next request URL; only its cursor value is kept and requests stay on the configured file endpoint. Older full-link cursors still work when they point at the configured endpoint

## 🐞 Fixed (cont. 6)

* Azure Realtime and WebSocket Panics - An unmapped ephemeral token on Azure realtime returns 400 invalid_request_error instead of crashing on a missing key config, and a panic inside a WebSocket session (realtime, live, Responses) drops only that connection instead of the process
* Realtime Sessions Priced - Realtime WebSocket and WebRTC turns on models such as openai/gpt-realtime now use the realtime pricing row, so log costs and governance budgets are no longer left at zero
* Compat Output Token Fitting on Fallbacks - With should_convert_params on, the output token cap and thinking budget are now fitted to the model each attempt actually reaches (fallbacks and aliased deployments included) instead of once before key selection, and a lowered cap no longer leaves a thinking budget above the model's own maximum (for example 65534 on gemini-2.5-flash). Each change is logged in the routing logs
* Anthropic Retargeting to Smaller Models - When a routing rule or fallback sends a request sized for a large Claude model to a smaller one, max_tokens is lowered to the target's datasheet ceiling (unless the output-300k beta is on) and adaptive thinking becomes enabled with a derived budget_tokens on Haiku 4.5, Sonnet 4.5 and Opus 4.5, instead of returning 400
* OpenAI Custom Tools on Older Models - A datasheet row with supports_custom_tools: false (for example gpt-4o) now gets custom (freeform) tools as function tools with one string input parameter, with tool choice, allowed_tools, replayed custom tool calls and namespace tools rewritten to match, and calls returned to the client as custom_tool_call
* Sampling Params on Non-Reasoning Defaults - The datasheet field default_reasoning_effort now decides whether a request with no reasoning.effort reasons, so models such as gpt-5.6-sol that default to none keep temperature and other sampling fields
