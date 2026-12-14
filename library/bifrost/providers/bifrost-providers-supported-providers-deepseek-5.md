---
title: "DeepSeek: Caveats (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/deepseek.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use DeepSeek: Caveats (cont. 2)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-deepseek.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-deepseek-4.md
---

# DeepSeek

> Source: https://docs.getbifrost.ai/providers/supported-providers/deepseek.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use DeepSeek: Caveats (cont. 2).

## Caveats (cont. 2)

> [accordion] Extra Parameters Not Passed Through in Anthropic-Compatible Mode
>
> Severity: Low
> Behavior: Extra parameters are merged into the outbound request body by default on the OpenAI-compatible path (Chat and Text Completions), but not on the Anthropic-compatible path
> Impact: Provider-specific extra_params set on a request may be silently dropped when use_anthropic_endpoints is enabled
> Code: BifrostContextKeyPassthroughExtraParams is set in the OpenAI-compatible branches of ChatCompletion/ChatCompletionStream (and in TextCompletion/TextCompletionStream), but not in the Anthropic-compatible branches, in core/providers/deepseek/deepseek.go

> [accordion] Mixed Endpoint Compatibility
>
> Severity: Medium
> Behavior: Text Completions always use DeepSeek's OpenAI-compatible beta endpoint (/beta/completions, bearer token auth) regardless of use_anthropic_endpoints. Chat Completions and the Responses API use DeepSeek's OpenAI-compatible endpoints by default, or its Anthropic-compatible endpoint (/anthropic/v1/messages, x-api-key auth) when use_anthropic_endpoints is enabled
> Impact: When Anthropic-compatible mode is enabled, parameters and behavior documented for the [OpenAI provider](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md) no longer apply to DeepSeek Chat Completions or Responses — refer to the [Anthropic provider](by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic.md) docs for those instead
> Code: ChatCompletion, ChatCompletionStream, Responses, and ResponsesStream in core/providers/deepseek/deepseek.go branch on anthropic.ResolveUseAnthropicEndpoints; TextCompletion and TextCompletionStream always delegate to the openai package
