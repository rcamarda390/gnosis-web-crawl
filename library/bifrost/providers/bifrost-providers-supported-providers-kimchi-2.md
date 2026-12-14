---
title: "Kimchi: 2. Responses API"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/kimchi.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Kimchi: 2. Responses API."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-kimchi.md
---

# Kimchi

> Source: https://docs.getbifrost.ai/providers/supported-providers/kimchi.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Kimchi: 2. Responses API.

## 2. Responses API

Converted internally to Chat Completions:

```
ResponsesRequest → ChatRequest → ChatCompletion → ResponsesResponse
```

Same parameter support as Chat Completions. previous_response_id and conversation are not carried over to the chat request, so send the full conversation history in input. Reasoning from chat responses becomes a reasoning output item.

## 3. List Models

Lists the models your key can use from Kimchi's /v1/models, prefixed with kimchi/. When Kimchi returns a context_window for a model, Bifrost reports it as the model's context length. Otherwise, context length and token limits come from Bifrost's model catalog when it has an entry for the model.

## 4. Embeddings

Kimchi's OpenAI-compatible /v1/embeddings endpoint, used through the standard embeddings interface. Embedding models such as bge-m3 are listed by /v1/models.

## Streaming and Timeouts

How the default network configuration applies to Kimchi:

* While a model produces no output (before the first token or mid-stream), Kimchi sends SSE keep-alive comments more often than Bifrost's per-chunk idle timeout (stream_idle_timeout_in_seconds, default 120). Every received byte resets that timer, so long silent stretches do not end the stream.
* If a stream stays silent for a long time, Kimchi ends it with a final chunk that carries an error object (type: "overloaded_error"). Bifrost returns it as a regular stream error, the same as a mid-stream error from any other provider.
* Non-streaming requests are bounded by default_request_timeout_in_seconds (default 300). Raise it in the provider's [network configuration](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers.md) if you run very long non-streaming generations.
* When a model is busy, Kimchi can reject a request with a retryable 503 overloaded_error. Bifrost does not retry by default (max_retries is 0), so set max_retries to 2 or more:

```json theme={null}
{
  "providers": {
    "kimchi": {
      "network_config": {
        "max_retries": 2
      }
    }
  }
}
```

## Unsupported Features

| Feature | Reason |
| - | - |
| Text Completions | Not offered by Kimchi API |
| Image Generation | Not offered by Kimchi API |
| Speech/TTS | Not offered by Kimchi API |
| Transcription/STT | Not offered by Kimchi API |
| Batch Operations | Not supported by the Kimchi provider |
| File Management | Not supported by the Kimchi provider |

## Caveats

> [accordion] Pricing
>
> Severity: Low
> Behavior: Costs are computed from Bifrost's model catalog
> Impact: A Kimchi model without a catalog price is not costed
> Fix: Add the model's price as a [pricing override](by-subject/bifrost/providers/bifrost-providers-custom-pricing.md)

> [accordion] Parameter Filtering
>
> Severity: Low
> Behavior: OpenAI-specific parameters filtered out
> Impact: prompt\_cache\_key, verbosity, store and the other fields listed above are removed
> Code: filterOpenAISpecificParameters
