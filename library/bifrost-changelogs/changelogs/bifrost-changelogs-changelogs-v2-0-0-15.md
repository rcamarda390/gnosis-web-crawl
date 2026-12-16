---
title: "v2.0.0: 🐙 Closed GitHub Issues (cont. 8)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: 🐙 Closed GitHub Issues (cont. 8)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-14.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-16.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: 🐙 Closed GitHub Issues (cont. 8).

## 🐙 Closed GitHub Issues (cont. 8)

* feat: ResponsesResponseError.Type and a shared Responses stream-error normalizer so terminal error/response.failed events inside an HTTP 200 Azure SSE stream surface as errors with their nested type, code and message on both create-stream and retrieve-stream paths (thanks [@dani29](https://github.com/dani29)!)
* feat: ServiceTier on StreamAccumulatorResult, with Anthropic's service_tier from message_start latched onto the final chunk of chat and Responses streams
* feat: OpenRouter speech and transcription through the OpenAI-compatible audio handlers instead of returning unsupported-operation errors
* fix: preserve max_tokens for OpenCode-compatible chat endpoints (thanks [@Alex-wangyang](https://github.com/Alex-wangyang)!)
* fix: HuggingFace chat streaming completed with zero tokens and therefore zero cost while non-streaming calls on the same models priced correctly, for two reasons: HuggingFace was listed as a provider that omits the [DONE] marker (it sends one), which made the shared OpenAI streaming loop break on the first finish_reason and discard the trailing usage-only chunk that several router inference providers emit; and stream_options.include_usage never reached the router because the shared streaming handler returns early when a provider supplies a custom request converter. Both are corrected, and an explicit stream_options from the caller still wins (thanks [@elliottrabac](https://github.com/elliottrabac)!)
* fix: preserve the caller's JSON Schema key order for structured outputs - ChatParameters.UnmarshalJSON holds response_format as raw bytes and the new ChatResponseFormat reader splices them verbatim into OpenAI, Anthropic, Bedrock, Gemini (unless a union type array needs normalizing) and Cohere requests, and ResponsesTextConfigFormatJSONSchema re-encodes in the decoded key sequence, because OpenAI structured outputs generate fields in the declared order and a re-sorted schema silently changes model behavior

## 🐙 Closed GitHub Issues (cont. 9)

* fix: open reasoning stream items that carry both an encrypted payload and a visible summary as thinking blocks instead of redacted_thinking on the Anthropic egress, with isReasoningItem and reasoningPayloadAndSummary shared by the native-reasoning and misclassified-function-call branches
* fix: replayed thinking blocks through the Anthropic ingress with a bedrock/ model prefix: content-less tool_result blocks are kept, interleaved text/tool-use/thinking order is preserved by the grouped converter, incomplete maps to error on Converse toolResult.status, and buffered reasoning is consumed by the item that owns it, so multi-turn tool use no longer wedges
* fix: Gemini/Vertex HTTP 400s on Claude Code traffic routed through /anthropic/v1/messages: trailing assistant prefills are trimmed on both the Responses and chat paths, mid-conversation system messages are inlined in place instead of hoisted into systemInstruction, and AnthropicMessageResponse gains ExtraFields
* fix: alias Bedrock toolUseId/toolResultId values longer than 64 characters or outside [a-zA-Z0-9_.:-] (such as Gemini thought-signature IDs) with a deterministic hash prefix, applied identically on tool_use and tool_result in both the Responses and chat converters
* fix: route Grok (xai.) models through the openai/v1 Mantle path on Bedrock and Bedrock Mantle, since they have no Converse equivalent
* fix: register Bedrock Mantle in ProviderSendsDoneMarker so its streams end after finish_reason instead of waiting for a [DONE] marker
* fix: include OpenRouter embedding models from /v1/embeddings/models in ListModels, merged case-insensitively and best-effort
* fix: force reasoning.effort to "none" for models that reason by default but do not support reasoning with tool calls when they advertise supports_none_reasoning_effort, instead of dropping reasoning outright
