---
title: "v2.2.0: 🐙 Closed GitHub Issues (cont. 7)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.0: 🐙 Closed GitHub Issues (cont. 7)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-12.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-14.md
---

# v2.2.0

> Source: https://docs.getbifrost.ai/changelogs/v2.2.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.0: 🐙 Closed GitHub Issues (cont. 7).

## 🐙 Closed GitHub Issues (cont. 7)

* fix: gzip-encoded unary responses are now classified for large-response mode by decompressed size; Content-Length describes the compressed bytes, so a body that was small on the wire but large once decompressed used to be materialized in full past large_response_threshold
* fix: an OpenAI-compatible upstream that omits [DONE] and then goes silent after finish_reason no longer fails the stream when stream_idle_timeout_in_seconds fires. The chat and text completion read loops now treat an idle timeout after a terminal signal as a parked upstream, mark the stream parked so the connection is abandoned rather than drained, and synthesize the final chunk with the buffered finish_reason; a stall before finish_reason still surfaces as the idle-timeout error
* fix: a streamed upstream that drops the connection mid-body is again reported as the retryable 502 provider closed the stream before sending a completion marker error instead of a generic Error reading stream: unexpected EOF. The Bifrost round tripper's chunked decoder surfaced the drop as io.ErrUnexpectedEOF, which no provider read loop treats as end of stream; it now reports the plain io.EOF fasthttp always did and discards the half-read connection
* fix: fallbacks for image edit, image variation and video edit requests now reach the configured fallback provider and model. prepareFallbackRequest had no arm for those three types, so the shallow request copy kept the primary's sub-request pointer and the "fallback" attempt was routed back to the primary while RoutingInfo, the x-bifrost-routing-info-* headers, the log row and the fallback_index metric label reported it as a fallback. The helper now also verifies the prepared request targets the fallback provider and model and skips the fallback with a warning otherwise, so a future request type added without an arm fails loudly instead of silently re-running the primary

## 🐙 Closed GitHub Issues (cont. 8)

* fix: route Bedrock Claude requests that carry a compact_20260112 edit to InvokeModel / InvokeModelWithResponseStream with the native Anthropic Messages body, so server-side compaction works on bedrock/ models, including keys that pin an inference-profile ARN. AWS documents compaction as unsupported on the Converse API, which previously received the edit and silently ignored it
* feat: serve Anthropic tool search (tool_search_tool_*, defer_loading) on bedrock/ Claude models by routing those requests to InvokeModel / InvokeModelWithResponseStream, the only Bedrock API AWS allows it on; CountTokens counts such requests with the same InvokeModel body via the invokeModel input
* fix: a reasoning.context value the target model does not accept is now dropped on the OpenAI and Azure Responses path, so all_turns on the original gpt-5 family incl. gpt-5-pro, gpt-5.1 to gpt-5.3, and the o-series runs under the model's own current_turn default instead of failing with Unsupported value: 'all_turns' is not supported with the 'gpt-5-pro' model; gpt-5.4, gpt-5.5 and gpt-5.6 keep it. The accepted values come from the datasheet row supported_reasoning_contexts (new ModelCapabilities field and ModelCaps.SupportedReasoningContexts), falling back to a name-based default of auto and current_turn everywhere plus all_turns on gpt-5.4+
