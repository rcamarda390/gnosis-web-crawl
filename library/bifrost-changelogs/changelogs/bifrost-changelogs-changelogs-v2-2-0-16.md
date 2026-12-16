---
title: "v2.2.0: 🐙 Closed GitHub Issues (cont. 13)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.0: 🐙 Closed GitHub Issues (cont. 13)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-15.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-17.md
---

# v2.2.0

> Source: https://docs.getbifrost.ai/changelogs/v2.2.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.0: 🐙 Closed GitHub Issues (cont. 13).

## 🐙 Closed GitHub Issues (cont. 13)

* feat: bifrost_error_requests_total gains a normalized error_type label drawn from a closed, prefix-structured vocabulary (caller_*, policy_*, provider_*, bifrost_*, _OTHER), so a 429 from a governance rate limit is distinguishable from a 429 from an upstream provider, a 403 from a blocked model from one from a bad key, and a 503 Bifrost shed under queue pressure from an upstream overload. ClassifyErrorType resolves a declared ExtraFields.ErrorType first, then Bifrost's own string markers, then the upstream status code; it deliberately ignores the provider's own error.type and error.code strings, which disagree across providers for the same condition. Values are prefixed by fault domain so an alarm expression can match a family with a single regex
* fix: Azure Foundry deployments of Fireworks-hosted models are no longer silently capped at 4096 output tokens on /openai/v1/responses, where Microsoft routes those models through chat completions internally. The Azure provider checks the model's datasheet supported_endpoints and, when /v1/responses is absent, transparently serves both Responses and ResponsesStream through /openai/v1/chat/completions and converts the result back to the Responses shape; a model with an explicit /v1/responses entry or no datasheet row at all is unchanged. Separately, ToAnthropicResponsesResponse now follows StopReason > IncompleteDetails > tool_use inference > end_turn, so a turn truncated by the output-token cap on any OpenAI-shaped Responses provider reports stop_reason: max_tokens instead of hiding the truncation as end_turn
* fix: DeepSeek chat requests move max_completion_tokens into max_tokens on the wire. DeepSeek's chat-completions endpoint only recognizes the legacy field and silently ignores max_completion_tokens, so the limit had no effect; this matches the behaviour already in place for Opencode and Ollama

## 🐙 Closed GitHub Issues (cont. 14)

* feat: guardrail redaction gains an identity-based transformation path for provider-native request and response bodies, so exact provider-managed rewrites such as Model Armor and Bedrock land in the correct native JSON field even when the same text value appears in several fields. TextTargetID, TextTargetIDForIndex and TextRewrite identify each guardrail-visible field by a stable ID rather than by content value; RawRequestBodyTextTransformer and RawResponseTextTransformer let integrations register handlers on the request context; and rewriteRawJSONTextTargets validates target uniqueness, verifies each Original value before patching and re-reads the written value after, so stale or mismatched normalized text cannot silently rewrite the wrong field
* feat: guardrail redaction covers LLM tool-call arguments, Chat function arguments, Responses function arguments and custom-tool input, across the Anthropic streaming and non-streaming paths. input_json_delta events are inspected and rewritten alongside text_delta, reading and writing delta.partial_json; collectAnthropicArgumentStringPaths recursively collects string-valued paths inside a tool_use block's input without touching tool names, IDs or definitions; BifrostResponsesStreamResponse gained Input to carry the full custom-tool payload on custom_tool_call_input.done; and DeepCopyResponsesMessage deep-copies ResponsesCustomToolCall so a copied message cannot mutate the original
