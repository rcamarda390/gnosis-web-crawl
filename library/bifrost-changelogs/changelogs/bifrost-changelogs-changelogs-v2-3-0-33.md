---
title: "v2.3.0: 🐙 Closed GitHub Issues (cont. 11)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: 🐙 Closed GitHub Issues (cont. 11)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-32.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-34.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: 🐙 Closed GitHub Issues (cont. 11).

## 🐙 Closed GitHub Issues (cont. 11)

* fix: keep reasoning item ids and encrypted tokens through bedrock converse and chat-to-responses replays; forward store
* fix: preserve thinking block order for bare claude model ids
* fix: computer tool actions array, computer tool muxing and server tool cache\_control
* fix: omit null logprobs on history output\_text and keep stream extra\_fields on the openai responses drop-in
* fix: send only OpenAI embedding params to OpenAI-compatible providers; label Cohere embeddings\_by\_type
* fix: gemini \$ref tool outputs, vertex express auth and image/transcription extra params on fallbacks
* fix: fan out gemini embedding taskType and title per entry
* fix: capture raw request on bedrock and vertex embeddings
* fix: forward anthropic extra params through bedrock conversion (thanks [@wangrat](https://github.com/wangrat)!)
* fix: accept matching reasoning\_effort and reasoning.effort (thanks [@Daltonganger](https://github.com/Daltonganger)!)
* fix: align typesafe validation and fidelity with the typesafe sdk
* fix: bound per-provider model list polls and resume pagination after the last returned id (thanks [@novai42](https://github.com/novai42)!)
* fix: allow empty copilot key values for github app auth and distinguish 422 permission errors
* fix: cohere replay thinking order, decisions tool\_choice gate, served tier on chat bridge, bare sonar routing, mcp server\_label, legacy prompt framing
* fix: hold back retried stream errors from post-hooks
* fix: end large-response previews on a utf-8 boundary
* fix: float weighted key selection that ignores negative or non-finite weights
* fix: session affinity skips direct-key fallbacks and caller key pins, drops bindings to removed keys in single-key pools, and falls back to sibling keys when a session-bound key is rejected outright
* fix: read the message context before abandoning delivery
* fix: route code-mode tool results through PostMCPHook before logging

## 🐙 Closed GitHub Issues (cont. 12)

* fix: MCP agent loop keeps earlier turns, the turn-1 route and caller cache points
* fix: keep the live MCP connection on a failed make-before-break re-dial and reconnect after a failed live-connection check
* fix: preserve pending\_verification through EnableClient and the connection checker
* fix: report a rejected inbound bearer token separately from a missing one in token exchange
* fix: treat only masked placeholders as keep-stored for OAuth credentials
* fix: redact x-bf-vk in captured request headers
* fix: add BifrostError.EffectiveHTTPStatus as the single source for the status a caller received
* fix: add span attribute helpers for chat tools export
* fix: defer trace completion for abandoned deliveries

Framework

1.9.0
