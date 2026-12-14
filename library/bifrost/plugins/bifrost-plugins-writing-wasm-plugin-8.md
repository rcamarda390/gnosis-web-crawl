---
title: "Writing WASM Plugins (Deprecated): Getting Started (cont. 13)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing WASM Plugins (Deprecated): Getting Started (cont. 13)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin-7.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin-9.md
---

# Writing WASM Plugins (Deprecated)

> Source: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing WASM Plugins (Deprecated): Getting Started (cont. 13).

## Getting Started (cont. 13)

>         request: Some(input.request),
>         has_short_circuit: false,
>         ..Default::default()
>     };
>
>     write_string(&serde_json::to_string(&output).unwrap())
> }
>
> #[derive(Deserialize)]
> struct PostHookInput {
>     context: HashMap<String, serde_json::Value>,
>     response: serde_json::Value,
>     error: serde_json::Value,
>     has_error: bool,
> }
>
> #[derive(Serialize, Default)]
> struct PostHookOutput {
>     context: HashMap<String, serde_json::Value>,
>     #[serde(skip_serializing_if = "Option::is_none")]
>     response: Option<serde_json::Value>,
>     #[serde(skip_serializing_if = "Option::is_none")]
>     error: Option<serde_json::Value>,
>     has_error: bool,
>     hook_error: String,
> }
>
> #[no_mangle]
> pub extern "C" fn post_hook(input_ptr: u32, input_len: u32) -> u64 {
>     let input_str = read_string(input_ptr, input_len);
>
>     let input: PostHookInput = match serde_json::from_str(&input_str) {
>         Ok(i) => i,
>         Err(e) => {
>             let output = PostHookOutput {
>                 hook_error: format!("Parse error: {}", e),
>                 ..Default::default()
>             };
>             return write_string(&serde_json::to_string(&output).unwrap());
>         }
>     };
>
>     let mut context = input.context;
>     context.insert("from-post-hook".to_string(), serde_json::json!("rust-wasm"));
>
>     let output = PostHookOutput {
>         context,
>         response: Some(input.response),
>         error: Some(input.error),
>         has_error: input.has_error,
>         hook_error: String::new(),
>     };
>
>     write_string(&serde_json::to_string(&output).unwrap())
> }
>
> #[no_mangle]
> pub extern "C" fn cleanup() -> i32 {
>     unsafe { CONFIG = None; }
>     0 // Success
> }
> ```
>
> ### Step 4: Build
>
> ```bash theme={null}
> cargo build --release --target wasm32-unknown-unknown
> cp target/wasm32-unknown-unknown/release/my_wasm_plugin.wasm build/plugin.wasm
> ```
>

## Getting Started (cont. 14)

> Optional - Optimize with wasm-opt:
>
> ```bash theme={null}
> wasm-opt -Os -o build/plugin.wasm build/plugin.wasm
> ```
>
> Output: build/plugin.wasm

## http\_pre\_hook

> [!NOTE]
>
> Header and Query Parameter Handling: Headers and query parameters in request.headers and request.query preserve the original casing sent by the client. When looking up headers/query params, you should perform case-insensitive comparisons in your WASM plugin code to handle various casing (e.g., Content-Type, content-type, CONTENT-TYPE).
>
> For Go native plugins, use the built-in CaseInsensitiveHeaderLookup() and CaseInsensitiveQueryLookup() helper methods.

Input:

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

Output:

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
