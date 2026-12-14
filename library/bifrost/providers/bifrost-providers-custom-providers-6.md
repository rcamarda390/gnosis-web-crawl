---
title: "Custom Providers: Streaming Termination"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-providers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Custom Providers: Streaming Termination."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-custom-providers.md
  - by-subject/bifrost/providers/bifrost-providers-custom-providers-5.md
  - by-subject/bifrost/providers/bifrost-providers-custom-providers-7.md
---

# Custom Providers

> Source: https://docs.getbifrost.ai/providers/custom-providers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Custom Providers: Streaming Termination.

## Streaming Termination

Most OpenAI-compatible providers end a stream with a data: [DONE] marker, and Bifrost reads until it arrives so that a trailing usage-only chunk — which many providers send after finish_reason — is not lost.

Bifrost also ends the stream on its own, with no configuration, when an upstream omits [DONE] after finish_reason:

* the upstream closes the connection: the stream ends immediately
* the upstream keeps the connection open and sends SSE heartbeat comments: the stream ends on the second consecutive comment after finish_reason, so a trailing usage chunk is still collected
* the upstream keeps the connection open and sends nothing: the stream ends cleanly once stream_idle_timeout_in_seconds elapses, with the buffered finish_reason. Usage is unavailable for that request if it never arrived

Set does_not_send_done_marker to true when your upstream instead ends streams on finish_reason and never sends [DONE]. Bifrost then stops reading as soon as finish_reason arrives:

```json theme={null}
{
    "custom_provider_config": {
        "base_provider_type": "openai",
        "does_not_send_done_marker": true
    }
}
```

> [!WARNING]
>
> On its own, does_not_send_done_marker discards a trailing usage-only chunk, because that chunk arrives *after* the finish_reason the stream stopped on. The request is then recorded with zero tokens and zero cost, which affects logging, pricing, virtual-key usage, budgets and cost attribution. Add wait_for_usage if your upstream sends one.

Add wait_for_usage when your upstream ends on finish_reason but still sends that trailing usage chunk. Bifrost requests it on every stream via stream_options.include_usage, so this keeps the read loop open just long enough to collect it:

```json theme={null}
{
    "custom_provider_config": {
        "base_provider_type": "openai",
        "does_not_send_done_marker": true,
        "wait_for_usage": true
    }
}
```

## Streaming Termination (cont. 1)

With wait_for_usage the stream ends on whichever comes first: the usage chunk, two consecutive heartbeat comments, the upstream closing the connection, or stream_idle_timeout_in_seconds. If your upstream may go silent without ever sending usage, set network_config.stream_idle_timeout_in_seconds low (5, say) on that provider so the last case does not hold the request for the default 120 seconds.

## Request Path Overrides

The request_path_overrides field allows you to override the default API endpoint paths for specific request types. This is useful when:

* Connecting to custom or self-hosted model providers
* Integrating with proxies that expect specific URL patterns
* Using provider forks with modified API paths

> [!WARNING]
>
> Not Supported: request_path_overrides is not supported for gemini and bedrock base provider types due to their specialized API implementations.

The field accepts a mapping of request types to either custom paths or full URLs:

Using Paths (relative to base_url):

```json theme={null}
{
    "request_path_overrides": {
        "chat_completion": "/v1/chat/completions",
        "chat_completion_stream": "/v1/chat/completions",
        "embedding": "/v1/embeddings",
        "text_completion": "/v1/completions"
    }
}
```

Using Full URLs (bypasses base_url):

```json theme={null}
{
    "request_path_overrides": {
        "chat_completion": "https://specific-endpoint.com/chat",
        "embedding": "http://another-service:8080/embeddings"
    }
}
```

> [!NOTE]
>
> When a full URL (with scheme and host) is provided in request_path_overrides, Bifrost will use that URL directly and ignore the base_url from network_config for that specific request type. This allows you to route different request types to completely different endpoints.

Example: OpenAI-Compatible Endpoint with Custom Paths
