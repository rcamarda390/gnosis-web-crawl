---
title: "DeepSeek: 3. Text Completions"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/deepseek.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use DeepSeek: 3. Text Completions."
relates_to: ["bifrost-providers-supported-providers-deepseek", "bifrost-providers-supported-providers-deepseek-3", "bifrost-providers-supported-providers-deepseek-5"]
---

# DeepSeek

> Source: https://docs.getbifrost.ai/providers/supported-providers/deepseek.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use DeepSeek: 3. Text Completions.

## 3. Text Completions

DeepSeek supports beta text/FIM (Fill-In-Middle) completions through `/beta/completions`, regardless of `use_anthropic_endpoints`:

| Parameter | Mapping |
| - | - |
| `prompt` | Sent as-is |
| `suffix` | Enables FIM mode — text that should follow the completion; sent as-is |
| `max_tokens` | max\_tokens |
| `temperature` | temperature |
| `top_p` | top\_p |
| `stop` | stop sequences |
| `echo` | echo |
| `logprobs` | logprobs |
| `extra_params` | Passed through to DeepSeek (e.g. `thinking` control) |

Setting `suffix` alongside `prompt` puts the request in FIM mode: DeepSeek generates the text that belongs between `prompt` and `suffix` rather than a plain continuation of `prompt`.

Response returns `choices[].text` with completion text.

***

## 4. Text Completions Streaming

Streaming text completions use DeepSeek's OpenAI-compatible SSE format on `/beta/completions`.

***

## 5. List Models

Lists available models from DeepSeek through `/models`.

***

## Unsupported Features

| Feature | Reason |
| - | - |
| Embedding | Not offered by DeepSeek API through this provider |
| Image Generation | Not offered by DeepSeek API through this provider |
| Speech/TTS | Not offered by DeepSeek API through this provider |
| Transcription/STT | Not offered by DeepSeek API through this provider |
| Batch Operations | Not offered by DeepSeek API through this provider |
| File Management | Not offered by DeepSeek API through this provider |
| Cached Content | Only Gemini and Vertex AI support cached content in Bifrost |
| Container Management | Not offered by DeepSeek API through this provider |
| Token Counting | Not offered by DeepSeek API through this provider |
| Rerank/OCR/Video | Not offered by DeepSeek API through this provider |

***

## Caveats

<Accordion title="Peak / Off-Peak Pricing">
  **Severity**: Medium
  **Behavior**: DeepSeek bills the V4 models at two different rates depending on the time of day. Peak is Monday-Friday `01:00-04:00` and `06:00-10:00` UTC; every other hour, weekends included, is off-peak at half the peak rate, across cache-hit input, cache-miss input, and output alike
  **Impact**: Bifrost prices this through the generic time-of-day fields (`off_peak_cost_multiplier` and `peak_hours`) on the model's pricing row. If those fields are absent from the pricing datasheet in use, DeepSeek requests bill at the peak rate around the clock, overstating cost for most of the week — set them with a [custom pricing override](/providers/custom-pricing#time-of-day-costs) to correct it. Peak vs off-peak is decided by the request's start time, so a stream crossing a boundary bills entirely at its start-time rate
  **Code**: `offPeakMultiplier` and `scaleUsageCost` in `framework/modelcatalog/datasheet/cost.go`
</Accordion>

<Accordion title="Default Base URL">
  **Severity**: Low
  **Behavior**: DeepSeek defaults to `https://api.deepseek.com`
  **Impact**: Custom DeepSeek-compatible deployments must override `network_config.base_url`
  **Code**: `NewDeepSeekProvider` sets the default base URL when no provider-level base URL is configured
</Accordion>

<Accordion title="Beta Text Completion Endpoint">
  **Severity**: Medium
  **Behavior**: Text completions are routed to `/beta/completions`
  **Impact**: FIM/text completion behavior follows DeepSeek's beta API contract and may differ from standard OpenAI `/completions`
  **Code**: `TextCompletion` and `TextCompletionStream` use `/beta/completions`
</Accordion>
