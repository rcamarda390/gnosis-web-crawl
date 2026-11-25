---
title: "Built-in Observability: Cancelled & Timed-Out Streams"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/default.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Built-in Observability: Cancelled & Timed-Out Streams."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-default.md
  - by-subject/bifrost/features/bifrost-features-observability-default-2.md
  - by-subject/bifrost/features/bifrost-features-observability-default-4.md
---

# Built-in Observability

> Source: https://docs.getbifrost.ai/features/observability/default.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Built-in Observability: Cancelled & Timed-Out Streams.

## Cancelled & Timed-Out Streams

When a chat completion, text completion, or Responses stream is cancelled or times out, Bifrost bills whatever usage the provider already reported. Many providers send usage only in the final event, so a stream cut short often has none. In that case Bifrost counts the prompt and the output received so far, and records the result as billed usage before governance, logging, and telemetry see the request, so all three agree.

## Cancelled & Timed-Out Streams (cont. 1)

* Tokenizer: by default every model is counted with o200k_base (newer OpenAI models) or cl100k_base. Bifrost also ships the Anthropic, DeepSeek, Llama 2, and Llama 3 vocabularies; list the ones you want in client.usage_estimation_tokenizers ("anthropic", "deepseek", "llama2", "llama3", or "all") and models in those families are counted with their own vocabulary. Claude 3 models are the exception: the Anthropic vocabulary does not match their tokenizer, so they stay on the base encodings even with "anthropic" listed. Each listed vocabulary loads in the background at startup (40–220 ms) and keeps 4–18 MB in memory. The setting can also be changed at runtime through PUT /api/config.
* Cost: the estimated usage is priced at the model's catalog rates, the same way reported usage is. A cost the provider itself reported is used instead, unless the provider is set to ignore_provider_cost.
* Provenance: estimated fields are marked in usage.estimation (prompt, completion, tokenizer). Provider-reported fields are never overwritten, except the provisional output count a Claude stream reports in message_start, which is replaced when the stream is cancelled before a later usage event. This applies to every provider that serves Claude's streaming format (Anthropic, Vertex, Bedrock, Azure and others).
* Requires stream accumulation: the estimate reads the output from the stream accumulator that this logging plugin (or the Maxim plugin) maintains. With neither enabled, only provider-reported usage is billed.
* Limits: only the first choice of an n > 1 stream is counted, and image or audio prompt content is not estimated.

## How It Works

The logging plugin intercepts all requests flowing through Bifrost using the plugin architecture, ensuring your LLM requests maintain optimal performance:

1. PreLLMHook: Captures request metadata (provider, model, input messages, parameters).
2. Async Processing: Logs are written in background goroutines with sync.Pool optimization.
3. PostLLMHook: Updates log entry with response data (output, tokens, cost, latency, errors).
4. Real-time Updates: WebSocket broadcasts keep the UI synchronized.

All logging operations are non-blocking, ensuring your LLM requests maintain optimal performance.
