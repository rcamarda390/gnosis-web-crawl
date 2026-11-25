---
title: "Built-in Observability"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/default.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Built-in Observability."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-default-2.md
---

# Built-in Observability

> Source: https://docs.getbifrost.ai/features/observability/default.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Built-in Observability.

> Monitor and analyze every AI request and response in real-time. Track performance, debug issues, and gain insights into your AI application's behavior with comprehensive request tracing.

## Overview

Bifrost includes built-in observability, a powerful feature that automatically captures and stores detailed information about every AI request and response that flows through your system. This provides structured, searchable data with real-time monitoring capabilities, making it easy to debug issues, analyze performance patterns, and understand your AI application's behavior at scale.

All LLM interactions are captured with comprehensive metadata including inputs, outputs, tokens, costs, and latency. The logging plugin operates asynchronously with zero impact on request latency.

Live Log Stream Interface

## What's Captured

Bifrost traces comprehensive information for every request, without any changes to your application code.

Complete Request Tracing Overview

## Request Data

* Input Messages: Complete conversation history and user prompts
* Model Parameters: Temperature, max tokens, tools, and all other parameters
* Provider Context: Which provider and model handled the request
* Prompt Tracking: When the [Prompts plugin](https://docs.getbifrost.ai/features/prompt-repository/prompts-plugin.md) is active, the log captures the selected prompt name, version number, and ID for full traceability

## Response Data

* Output Messages: AI responses, tool calls, and function results
* Performance Metrics: Latency and token usage
* Status Information: Success or error details

## Guardrail Redaction

When Enterprise guardrail redaction is enabled, Bifrost logs store the redacted form of any content that the guardrail provider detected:

* runtime mode stores the same redacted content sent at runtime.
* logs_only mode leaves runtime content raw but stores reversible placeholders in logs.
* runtime_reversible mode stores the same reversible placeholders used at runtime.

Log detail responses include redaction_mapping only for users with Logs:Reveal. If disable_content_logging is enabled, Bifrost skips request/response content and does not persist reveal data for that log.

For the full mode matrix, see [Guardrail Redaction](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md).

## Retry & Key Selection <sup>v1.5.0-prerelease4+</sup>

When Bifrost retries a request (per-key failure or transient network/5xx error) the following fields are recorded:

| Field | Meaning |
| - | - |
| selected_key_id / selected_key_name | The API key that successfully served the request. null when all attempts failed - use attempt_trail to see which keys were tried. |
| number_of_retries | Total number of attempts minus one. Does not indicate which key was used on each attempt. |
| attempt_trail | Ordered array of every attempt. Each entry contains attempt, key_id, key_name, fail_reason (set on every failed attempt, including the terminal one, except one the caller cancelled; omitted from the JSON on a successful or cancelled attempt), failure_class and status_code (set on every failed attempt, including transport failures where the provider never answered: those are classed transient and carry Bifrost's synthetic 502; an attempt that ran out of time is classed timeout with 504, and one the caller cancelled is classed cancelled with 499 and no fail_reason; see [how failures are classified](https://docs.getbifrost.ai/features/retries-and-fallbacks.md#how-failures-are-classified)), retry_after_ms (the provider's own wait for that attempt, omitted when it gave none; see [provider retry hints](https://docs.getbifrost.ai/features/retries-and-fallbacks.md#provider-retry-hints)), and triggered_rotation (always present; true only when this attempt's per-key failure (a rate limit, a rejected credential, an exhausted quota, a model this key cannot reach, a retired model, or a region block on this key's project or account) caused the next retry to switch to a different key, false otherwise). |
