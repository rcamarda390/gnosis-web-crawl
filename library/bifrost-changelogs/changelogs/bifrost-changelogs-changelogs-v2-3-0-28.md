---
title: "v2.3.0: 🐙 Closed GitHub Issues (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: 🐙 Closed GitHub Issues (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-27.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-29.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: 🐙 Closed GitHub Issues (cont. 1).

## 🐙 Closed GitHub Issues (cont. 1)

* [#7275](https://github.com/maximhq/bifrost/issues/7275) - \[Bug]: gpt-6-astra / Foundry: tools + reasoning on /v1/chat/completions still 400 after #5231
* [#7341](https://github.com/maximhq/bifrost/issues/7341) - \[Bug]: Gemini Responses stream - response.completed.Output is empty when parts and finishReason share one frame
* [#7342](https://github.com/maximhq/bifrost/issues/7342) - \[Bug]: Gemini Responses stream drops a generated image part that carries a thoughtSignature
* [#7344](https://github.com/maximhq/bifrost/issues/7344) - \[Bug]: strict, allowed\_tools, parallel\_tool\_calls and allowed\_callers are dropped in provider conversion
* [#7347](https://github.com/maximhq/bifrost/issues/7347) - \[Bug]: PUT /api/governance/virtual-keys/{id} silently sets allow\_all\_keys=false and drops key associations when key\_ids is omitted (GET does not return key\_ids)
* [#7388](https://github.com/maximhq/bifrost/issues/7388) - \[Bug]: Gemini & Vertex Providers: Missing N Parameter Mapping to CandidateCount in Chat Completions
* [#7415](https://github.com/maximhq/bifrost/issues/7415) - \[Feature]: Support OpenRouter’s native Decisions API
* [#7438](https://github.com/maximhq/bifrost/issues/7438) - \[Bug]: otel HTTP telemetry uses deprecated semconv; no http.route or http.server.request.duration
* [#7446](https://github.com/maximhq/bifrost/issues/7446) - \[Bug]: otel HTTP metrics exporter ignores https scheme when insecure is omitted (defaults true)
* [#7450](https://github.com/maximhq/bifrost/issues/7450) - \[Bug]: Semantic cache panics while marshaling /v1/responses
* [#7560](https://github.com/maximhq/bifrost/issues/7560) - \[Bug]: semantic\_cache serves a chat.completion entry to a /v1/responses caller because the direct cache key omits the request family
* [#7572](https://github.com/maximhq/bifrost/issues/7572) - PUT /api/providers/{provider}/keys/{key_id}: partial update silently wipes key value and weight (destructive merge default)

## 🐙 Closed GitHub Issues (cont. 2)

* [#7580](https://github.com/maximhq/bifrost/issues/7580) - \[Feature]: Allow OpenAI reasoning.mode ("pro") on Chat Completions and carry it through chat→responses conversion
* [#7581](https://github.com/maximhq/bifrost/issues/7581) - \[Bug]: Complexity Router: fails to find provider config unless provider name is all-lowercase
* [#7584](https://github.com/maximhq/bifrost/issues/7584) - UI: Recharts warns width(-1)/height(-1) on Dashboard, LLM Logs and MCP Logs
* [#7599](https://github.com/maximhq/bifrost/issues/7599) - \[Bug]: TypeSafe native compatibility rejects SDK-valid inputs and loses payload/response fidelity
* [#7601](https://github.com/maximhq/bifrost/issues/7601) - \[Bug]: /v1/responses for Anthropic and Gemini omits status and does not signal max\_output\_tokens truncation
* [#7610](https://github.com/maximhq/bifrost/issues/7610) - Provider harness: group 25 (DeepSeek Anthropic-Compatible Migration) runs on the OpenAI-compatible endpoint - is use\_anthropic\_endpoints meant to be set?
* [#7613](https://github.com/maximhq/bifrost/issues/7613) - \[Bug]: Bedrock Converse drops cache\_control on file/document content blocks
* [#7634](https://github.com/maximhq/bifrost/issues/7634) - Access profile summary shows "All models" when blocked models are configured
* [#7649](https://github.com/maximhq/bifrost/issues/7649) - \[Bug]: Bedrock provider drops extended-thinking token count (output_tokens_details.thinking_tokens) that AWS returns
* [#7659](https://github.com/maximhq/bifrost/issues/7659) - \[Bug]: mirrored reasoning params (reasoning\_effort + reasoning.effort, equal values) rejected as 400 Invalid request payload
* [#7661](https://github.com/maximhq/bifrost/issues/7661) - \[Bug]: Reasoning Parameters renders an unlabeled 0 for reasoning.max_tokens
* [#7693](https://github.com/maximhq/bifrost/issues/7693) - \[Bug]: streamed chat completions omit delta.role when the request is converted to the Responses API
