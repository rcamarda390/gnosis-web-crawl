---
title: "Overview: Raw Request/Response Access"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: Raw Request/Response Access."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-overview.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-overview-5.md
---

# Overview

> Source: https://docs.getbifrost.ai/providers/supported-providers/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: Raw Request/Response Access.

## Raw Request/Response Access

Bifrost can optionally return the raw request that was sent to the provider and the raw response received back. This is useful for debugging, auditing, and understanding how Bifrost transforms requests between different provider formats.

What's included:

* raw_request - The exact request body (JSON/data structure) that was sent to the provider's API endpoint
* raw_response - The exact response body received from the provider (before Bifrost's normalization)
* Provider transformation details - Shows exactly how Bifrost converted your input to provider-specific format

Example: When you send a Chat Completions request with max_completion_tokens to Anthropic, Bifrost converts it to max_tokens in the raw request. Enabling raw request/response reveals this transformation.

```json theme={null}
{
  "extra_fields": {
    "provider": "anthropic",
    "raw_request": {
      "model": "claude-3-5-sonnet",
      "max_tokens": 4096,
      "messages": [...]
    },
    "raw_response": {
      "id": "msg_...",
      "type": "message",
      "content": [...],
      "usage": {
        "input_tokens": 123,
        "output_tokens": 456
      }
    }
  }
}
```

Streaming responses

For a streaming request, the provider sends many SSE frames rather than one body, so raw_response is the concatenation of all of them:

* Every SSE data: payload Bifrost read from the provider is included, in the order received.
* Payloads are joined by a blank line.
* The data: prefix itself is not included, and neither is the terminal [DONE] marker.

Frames that carry no forwardable content are included too. That matters most for the final usage frame: with stream_options.include_usage, OpenAI-compatible providers send the whole request's token counts on a last chunk whose choices array is empty. Bifrost bills from that frame, so keeping it in raw_response is what lets you reconcile a provider invoice against the normalized usage Bifrost reports.

## Raw Request/Response Access (cont. 1)

A complete captured stream therefore looks like this - the opening role-only frame, the content frames, the finish-only frame, and the usage-only frame:

```text theme={null}
{"id":"chatcmpl-123","object":"chat.completion.chunk","choices":[{"index":0,"delta":{"role":"assistant"},"finish_reason":null}],"usage":null}

{"id":"chatcmpl-123","object":"chat.completion.chunk","choices":[{"index":0,"delta":{"content":"Hello"},"finish_reason":null}],"usage":null}

{"id":"chatcmpl-123","object":"chat.completion.chunk","choices":[{"index":0,"delta":{},"finish_reason":"stop"}],"usage":null}

{"id":"chatcmpl-123","object":"chat.completion.chunk","choices":[],"usage":{"prompt_tokens":1000,"completion_tokens":100,"total_tokens":1100}}
```

A single streamed chunk's extra_fields.raw_response may hold more than one frame, since frames that produce no chunk of their own are carried by the next chunk that is sent - or, for the trailing finish and usage frames, by the terminal chunk. Parse the value as blank-line-separated payloads rather than as a single JSON object.

> [!NOTE]
>
> If a stream is interrupted, the provider may never send its usage frame. In that case it is absent from raw_response for the same reason it is absent from the wire.

Use cases:

* Debugging - Verify how your request was transformed for the specific provider
* Auditing - Track exactly what was sent to external APIs
* Cost analysis - See actual token counts before Bifrost's normalization
* Integration testing - Validate provider-specific transformations

Configuration options:

* [Go SDK Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-provider-configuration.md) - Configure SendBackRawResponse and other provider settings
* [Gateway Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) - Configure send_back_raw_response via API, UI, or config file

## Raw Request/Response Access (cont. 2)

> [!NOTE]
>
> Enabling raw request/response may increase response payload size and has
> minimal performance impact. Use it selectively in debugging/testing
> environments or when you need audit trails.
