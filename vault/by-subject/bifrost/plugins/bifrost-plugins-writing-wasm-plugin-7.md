---
title: "Writing WASM Plugins (Deprecated): Getting Started (cont. 8)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing WASM Plugins (Deprecated): Getting Started (cont. 8)."
relates_to: ["bifrost-plugins-writing-wasm-plugin", "bifrost-plugins-writing-wasm-plugin-6", "bifrost-plugins-writing-wasm-plugin-8"]
---

# Writing WASM Plugins (Deprecated)

> Source: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing WASM Plugins (Deprecated): Getting Started (cont. 8).

## Getting Started (cont. 8)

    ### Step 4: Build

    ```bash theme={null}
    cargo build --release --target wasm32-unknown-unknown
    cp target/wasm32-unknown-unknown/release/my_wasm_plugin.wasm build/plugin.wasm
    ```

    Optional - Optimize with wasm-opt:

    ```bash theme={null}
    wasm-opt -Os -o build/plugin.wasm build/plugin.wasm
    ```

    Output: `build/plugin.wasm`
  </Tab>
</Tabs>

## http\_pre\_hook

<Note>
  **Header and Query Parameter Handling**: Headers and query parameters in `request.headers` and `request.query` preserve the original casing sent by the client. When looking up headers/query params, you should perform case-insensitive comparisons in your WASM plugin code to handle various casing (e.g., `Content-Type`, `content-type`, `CONTENT-TYPE`).

  For Go native plugins, use the built-in `CaseInsensitiveHeaderLookup()` and `CaseInsensitiveQueryLookup()` helper methods.
</Note>

**Input:**

```json theme={null}
{
  "context": {
    "request_id": "abc-123"
  },
  "request": {
    "method": "POST",
    "path": "/v1/chat/completions",
    "headers": { "content-type": "application/json" },
    "query": {},
    "body": "<base64-encoded>"
  }
}
```

**Output:**

```json theme={null}
{
  "context": { "request_id": "abc-123", "custom_key": "value" },
  "request": { ... },
  "response": null,
  "has_response": false,
  "error": ""
}
```

To short-circuit with a response:

```json theme={null}
{
  "context": { ... },
  "request": null,
  "response": {
    "status_code": 200,
    "headers": { "Content-Type": "application/json" },
    "body": "<base64-encoded>"
  },
  "has_response": true,
  "error": ""
}
```

## http\_post\_hook

Called after the response is received from the LLM provider. Receives both the original request and the response.

**Input:**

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

**Output:**

```json theme={null}
{
  "context": { "request_id": "abc-123", "custom_key": "value", "post_processed": true },
  "error": ""
}
```

<Note>
  The `http_post_hook` is called in **reverse order** of `http_pre_hook`. Context values set in `http_pre_hook` are available in `http_post_hook`.
</Note>

<Warning>
  `http_post_hook` is **NOT called** for streaming responses. Use `http_stream_chunk_hook` instead.
</Warning>
