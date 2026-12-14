---
title: "DeepSeek: Caveats"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/deepseek.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use DeepSeek: Caveats."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-deepseek.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-deepseek-3.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-deepseek-5.md
---

# DeepSeek

> Source: https://docs.getbifrost.ai/providers/supported-providers/deepseek.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use DeepSeek: Caveats.

## Caveats

> [accordion] Peak / Off-Peak Pricing
>
> Severity: Medium
> Behavior: DeepSeek bills the V4 models at two different rates depending on the time of day. Peak is Monday-Friday 01:00-04:00 and 06:00-10:00 UTC; every other hour, weekends included, is off-peak at half the peak rate, across cache-hit input, cache-miss input, and output alike
> Impact: Bifrost prices this through the generic time-of-day fields (off_peak_cost_multiplier and peak_hours) on the model's pricing row. If those fields are absent from the pricing datasheet in use, DeepSeek requests bill at the peak rate around the clock, overstating cost for most of the week — set them with a [custom pricing override](by-subject/bifrost/providers/bifrost-providers-custom-pricing.md) to correct it. Peak vs off-peak is decided by the request's start time, so a stream crossing a boundary bills entirely at its start-time rate
> Code: offPeakMultiplier and scaleUsageCost in framework/modelcatalog/datasheet/cost.go

> [accordion] Default Base URL
>
> Severity: Low
> Behavior: DeepSeek defaults to https://api.deepseek.com
> Impact: Custom DeepSeek-compatible deployments must override network_config.base_url
> Code: NewDeepSeekProvider sets the default base URL when no provider-level base URL is configured

> [accordion] Beta Text Completion Endpoint
>
> Severity: Medium
> Behavior: Text completions are routed to /beta/completions
> Impact: FIM/text completion behavior follows DeepSeek's beta API contract and may differ from standard OpenAI /completions
> Code: TextCompletion and TextCompletionStream use /beta/completions

> [accordion] User Field Size Limit (Text Completions)
>
> Severity: Low
> Behavior: User field > 64 characters is silently dropped
> Impact: Longer user identifiers are lost
> Code: SanitizeUserField enforces 64-char max in the shared OpenAI converter, still used for Text Completions

## Caveats (cont. 1)

> [accordion] use\_anthropic\_endpoints Resolution Order
>
> Severity: Low
> Behavior: An alias-level use_anthropic_endpoints override always wins over the key-level setting for that alias; if neither is set, requests default to the OpenAI-compatible endpoints
> Impact: A single key can serve some aliases through OpenAI-compatible endpoints and others through the Anthropic-compatible endpoint
> Code: anthropic.ResolveUseAnthropicEndpoints in core/providers/anthropic/utils.go, used by ChatCompletion, ChatCompletionStream, Responses, and ResponsesStream in core/providers/deepseek/deepseek.go

> [accordion] Forced Tool Choice Disables Thinking (Mode-Dependent)
>
> Severity: Medium
> Behavior: When thinking is on (the default), Bifrost forces thinking: {"type": "disabled"} in the outbound request — for the generic tool_choice: "required" on the default OpenAI-compatible endpoint, or for a tool_choice pinning a specific named function on the Anthropic-compatible endpoint
> Impact: Prevents DeepSeek's "Thinking mode does not support this tool_choice" error for the combination each endpoint mode actually rejects; the other combination is left untouched on each path
> Code: disableThinkingForForcedToolChoice in core/providers/deepseek/deepseek.go (OpenAI-compatible path); core/providers/anthropic/chat.go and core/providers/anthropic/responses.go, gated on Provider == DeepSeek (Anthropic-compatible path)
