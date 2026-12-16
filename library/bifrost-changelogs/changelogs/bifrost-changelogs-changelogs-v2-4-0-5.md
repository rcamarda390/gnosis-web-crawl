---
title: "v2.4.0: 🐞 Fixed (cont. 2)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.4.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.4.0: 🐞 Fixed (cont. 2)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0-4.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0-6.md
---

# v2.4.0

> Source: https://docs.getbifrost.ai/changelogs/v2.4.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.4.0: 🐞 Fixed (cont. 2).

## 🐞 Fixed (cont. 2)

* Bedrock Tool Results and Prompt Caching - A tool message with one text block renders like the same content sent as a string, so prompt caching holds across turns
* Bedrock fallback-credit Beta - The fallback-credit-2026-06-01 beta header is no longer rewritten to a date Bedrock rejects
* Bedrock GLM Tool Schemas - The top-level tool-schema pattern that zai.glm-5.3 rejects is dropped
* Image Detail in Tool Outputs - input_image blocks inside a tool output get the default detail, so strict OpenAI-compatible backends such as self-hosted vLLM accept them
* Responses Reasoning Deltas - Reasoning delta events that carry only a signature keep their required delta field
* Mid-Conversation Tool Changes and Thinking Display - tool_addition / tool_removal blocks are stripped on surfaces without the mid-conversation tool changes beta, and thinking.display: "updates" gets its beta header or is downgraded where unsupported
* Responses WebSocket - Responses WebSocket sessions accept response.interrupt, stay on the same provider key across turns, retry a refused encrypted reasoning replay, and a failed passthrough Responses stream ends with response.failed
* Realtime Sessions - Realtime turn lifecycles, logs and upstream errors are corrected, so an audio commit no longer blocks the next response.create, and the client socket closes when the upstream ends the session
* OpenRouter Image Generation - Images returned on message.images and streamed delta.images reach the response
* Databricks - The output ceiling is sent as max_tokens, reasoning_effort becomes output_config.effort on adaptive-only Claude, and key aliases stay unprefixed when a virtual key load balances them

## 🐞 Fixed (cont. 3)

* List Models - Each list-models page is bounded instead of the whole walk, so paginated providers are no longer cut off in aggregate listings. Aliases allowed only by regex: entries are listed, Vertex OAuth keys with deployments or allowlists list the Model Garden catalog, unfiltered=true returns the whole catalog, and integration routes such as /anthropic/v1/models include max_input_tokens from the model catalog
* Image Pricing - Image models called over chat and Responses are priced from their image generation row, token rates fall back to per-image pricing when the row has none, Gemini image usage counts thoughtsTokenCount, and GitHub Copilot datasheet rows match their provider
* Routing - Complexity classification is skipped when other rule conditions already decide the outcome, and embeddings fall back to single-text requests when a batch is refused
* Latency and Spans - Multi-turn MCP code-mode requests keep upstream time across turns, streaming spans carry token usage, chunk count and TTFC, plugin post-hook spans have real durations, background spans stay out of the overhead breakdown, and bifrost_overhead_latency_microseconds is emitted in Prometheus
* Held Streams - A stream held by a plugin commits its response as soon as the upstream produces output instead of waiting for the whole generation
* MCP OAuth - Protected resource metadata is used only when its resource matches the MCP server URL (RFC 9728), abandoned OAuth installs are swept, an expired token with no refresh token is marked needs_reauth, a public client can change its authorize and token URLs without a secret, and token and header credential evictions reach other processes
* MCP Sessions and Errors - A 404 is treated as a dead session only on protocol revisions that have sessions, an upstream input_required returns a clear error, and a rejected credential is refreshed in the background when an auth retry is skipped
