---
title: "Writing WASM Plugins (Deprecated): http\\_post\\_hook"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing WASM Plugins (Deprecated): http\\_post\\_hook."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin-8.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin-10.md
---

# Writing WASM Plugins (Deprecated)

> Source: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing WASM Plugins (Deprecated): http\_post\_hook.

## http\_post\_hook

Called after the response is received from the LLM provider. Receives both the original request and the response.

Input:

```json theme={null}
{
  "context": {
    "request_id": "abc-123",
    "custom_key": "value"
  },
  "request": {
    "method": "POST",
    "path": "/v1/chat/completions",
    "headers": { "content-type": "application/json" },
    "query": {},
    "body": "<base64-encoded>"
  },
  "response": {
    "status_code": 200,
    "headers": { "content-type": "application/json" },
    "body": "<base64-encoded>"
  }
}
```

Output:

```json theme={null}
{
  "context": { "request_id": "abc-123", "custom_key": "value", "post_processed": true },
  "error": ""
}
```

> [!NOTE]
>
> The http_post_hook is called in reverse order of http_pre_hook. Context values set in http_pre_hook are available in http_post_hook.

> [!WARNING]
>
> http_post_hook is NOT called for streaming responses. Use http_stream_chunk_hook instead.

## http\_stream\_chunk\_hook

Called for each chunk during streaming responses, BEFORE the chunk is written to the client. This hook allows plugins to modify or filter streaming chunks in real-time.

Input:

```json theme={null}
{
  "context": {
    "request_id": "abc-123",
    "custom_key": "value"
  },
  "request": {
    "method": "POST",
    "path": "/v1/chat/completions",
    "headers": { "content-type": "application/json" },
    "query": {},
    "body": "<base64-encoded>"
  },
  "chunk": {
    "id": "chatcmpl-xxx",
    "object": "chat.completion.chunk",
    "created": 1234567890,
    "model": "gpt-4",
    "choices": [{"index": 0, "delta": {"content": "Hello"}, "finish_reason": null}]
  }
}
```

The chunk field contains a BifrostStreamChunk struct serialized as JSON. It will contain the data from whichever response type is active:

* Chat completion streaming: {"id":"...","object":"chat.completion.chunk","choices":[...],"model":"..."}
* Text completion streaming: {"id":"...","choices":[...]}
* Responses API streaming: {"type":"...","item":...}
* Speech/Transcription/Image streaming: respective response fields
* Error: {"error":{"type":"...","message":"..."}}

It does NOT include SSE framing (no data:  prefix or \n\n suffix).

> [!NOTE]
>
> Go Native vs WASM Plugins: In Go native plugins (.so), you work directly with *schemas.BifrostStreamChunk typed structs. In WASM plugins, this struct is serialized to JSON for crossing the WASM boundary. The underlying data structure is the same.

Output (pass through unchanged):

```json theme={null}
{
  "context": { "request_id": "abc-123", "custom_key": "value" },
  "chunk": {
    "id": "chatcmpl-xxx",
    "object": "chat.completion.chunk",
    "created": 1234567890,
    "model": "gpt-4",
    "choices": [{"index": 0, "delta": {"content": "Hello"}, "finish_reason": null}]
  },
  "has_chunk": true,
  "skip": false,
  "error": ""
}
```

Output (skip/filter chunk):

## http\_stream\_chunk\_hook (cont. 1)

```json theme={null}
{
  "context": { "request_id": "abc-123" },
  "chunk": null,
  "has_chunk": false,
  "skip": true,
  "error": ""
}
```

Output (modify chunk):

```json theme={null}
{
  "context": { "request_id": "abc-123" },
  "chunk": {
    "id": "chatcmpl-xxx",
    "object": "chat.completion.chunk",
    "created": 1234567890,
    "model": "gpt-4",
    "choices": [{"index": 0, "delta": {"content": "Modified!"}, "finish_reason": null}]
  },
  "has_chunk": true,
  "skip": false,
  "error": ""
}
```

> [!NOTE]
>
> The http_stream_chunk_hook is called in reverse order of http_pre_hook, same as other post-hooks.
