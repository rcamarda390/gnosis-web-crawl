---
title: "Built-in Observability"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/default.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Built-in Observability."
relates_to: ["bifrost-features-observability-default-2"]
---

# Built-in Observability

> Source: https://docs.getbifrost.ai/features/observability/default.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Built-in Observability.

> Monitor and analyze every AI request and response in real-time. Track performance, debug issues, and gain insights into your AI application's behavior with comprehensive request tracing.

## Overview

Bifrost includes **built-in observability**, a powerful feature that automatically captures and stores detailed information about every AI request and response that flows through your system. This provides structured, searchable data with real-time monitoring capabilities, making it easy to debug issues, analyze performance patterns, and understand your AI application's behavior at scale.

All LLM interactions are captured with comprehensive metadata including inputs, outputs, tokens, costs, and latency. The logging plugin operates **asynchronously** with zero impact on request latency.

<img src="https://mintcdn.com/bifrost/FIVhhIUMerbtYQ0u/media/ui-live-log-stream.gif?s=9a48141da59d5c357498fa35a62f4b16" alt="Live Log Stream Interface" width="1572" height="1080" data-path="media/ui-live-log-stream.gif" />

***

## What's Captured

Bifrost traces comprehensive information for every request, without any changes to your application code.

<img src="https://mintcdn.com/bifrost/pg2nvSfno0tQR_mg/media/ui-request-tracing-overview.png?fit=max&auto=format&n=pg2nvSfno0tQR_mg&q=85&s=9d8ad2ff7ca77f03dc2288641113cf06" alt="Complete Request Tracing Overview" width="3492" height="2358" data-path="media/ui-request-tracing-overview.png" />

## **Request Data**

* **Input Messages**: Complete conversation history and user prompts
* **Model Parameters**: Temperature, max tokens, tools, and all other parameters
* **Provider Context**: Which provider and model handled the request
* **Prompt Tracking**: When the [Prompts plugin](/features/prompt-repository/prompts-plugin) is active, the log captures the selected prompt name, version number, and ID for full traceability

## **Response Data**

* **Output Messages**: AI responses, tool calls, and function results
* **Performance Metrics**: Latency and token usage
* **Status Information**: Success or error details

## **Guardrail Redaction**

When Enterprise guardrail redaction is enabled, Bifrost logs store the redacted form of any content that the guardrail provider detected:

* `runtime` mode stores the same redacted content sent at runtime.
* `logs_only` mode leaves runtime content raw but stores reversible placeholders in logs.
* `runtime_reversible` mode stores the same reversible placeholders used at runtime.

Log detail responses include `redaction_mapping` only for users with `Logs:Reveal`. If `disable_content_logging` is enabled, Bifrost skips request/response content and does not persist reveal data for that log.

For the full mode matrix, see [Guardrail Redaction](/enterprise/guardrails/redaction).
