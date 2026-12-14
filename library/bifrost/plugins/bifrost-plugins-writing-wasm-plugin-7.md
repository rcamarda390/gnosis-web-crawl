---
title: "Writing WASM Plugins (Deprecated): Getting Started (cont. 11)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing WASM Plugins (Deprecated): Getting Started (cont. 11)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin-6.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin-8.md
---

# Writing WASM Plugins (Deprecated)

> Source: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing WASM Plugins (Deprecated): Getting Started (cont. 11).

## Getting Started (cont. 11)

>     let output = HTTPPreHookOutput {
>         context,
>         request: Some(input.request),
>         has_response: false,
>         ..Default::default()
>     };
>
>     write_string(&serde_json::to_string(&output).unwrap())
> }
>
> #[derive(Deserialize)]
> struct HTTPPostHookInput {
>     context: HashMap<String, serde_json::Value>,
>     request: serde_json::Value,
>     response: serde_json::Value,
> }
>
> #[derive(Serialize, Default)]
> struct HTTPPostHookOutput {
>     context: HashMap<String, serde_json::Value>,
>     error: String,
> }
>
> #[no_mangle]
> pub extern "C" fn http_post_hook(input_ptr: u32, input_len: u32) -> u64 {
>     let input_str = read_string(input_ptr, input_len);
>
>     let input: HTTPPostHookInput = match serde_json::from_str(&input_str) {
>         Ok(i) => i,
>         Err(e) => {
>             let output = HTTPPostHookOutput {
>                 error: format!("Parse error: {}", e),
>                 ..Default::default()
>             };
>             return write_string(&serde_json::to_string(&output).unwrap());
>         }
>     };
>
>     let mut context = input.context;
>     context.insert("from-http-post".to_string(), serde_json::json!("rust-wasm"));
>
>     let output = HTTPPostHookOutput {
>         context,
>         error: String::new(),
>     };
>
>     write_string(&serde_json::to_string(&output).unwrap())
> }
>
> #[derive(Deserialize)]
> struct HTTPStreamChunkHookInput {
>     context: HashMap<String, serde_json::Value>,
>     request: serde_json::Value,
>     chunk: String, // base64-encoded chunk
> }
>
> #[derive(Serialize, Default)]
> struct HTTPStreamChunkHookOutput {
>     context: HashMap<String, serde_json::Value>,
>     #[serde(skip_serializing_if = "Option::is_none")]
>     chunk: Option<String>, // base64-encoded chunk, None to skip
>     has_chunk: bool,
>     skip: bool,
>     error: String,
> }
>
> #[no_mangle]
> pub extern "C" fn http_stream_chunk_hook(input_ptr: u32, input_len: u32) -> u64 {

## Getting Started (cont. 12)

>     let input_str = read_string(input_ptr, input_len);
>
>     let input: HTTPStreamChunkHookInput = match serde_json::from_str(&input_str) {
>         Ok(i) => i,
>         Err(e) => {
>             let output = HTTPStreamChunkHookOutput {
>                 error: format!("Parse error: {}", e),
>                 ..Default::default()
>             };
>             return write_string(&serde_json::to_string(&output).unwrap());
>         }
>     };
>
>     // Pass through chunk unchanged
>     let output = HTTPStreamChunkHookOutput {
>         context: input.context,
>         chunk: Some(input.chunk),
>         has_chunk: true,
>         skip: false,
>         error: String::new(),
>     };
>
>     write_string(&serde_json::to_string(&output).unwrap())
> }
>
> #[derive(Deserialize)]
> struct PreHookInput {
>     context: HashMap<String, serde_json::Value>,
>     request: serde_json::Value,
> }
>
> #[derive(Serialize, Default)]
> struct PreHookOutput {
>     context: HashMap<String, serde_json::Value>,
>     #[serde(skip_serializing_if = "Option::is_none")]
>     request: Option<serde_json::Value>,
>     #[serde(skip_serializing_if = "Option::is_none")]
>     short_circuit: Option<serde_json::Value>,
>     has_short_circuit: bool,
>     error: String,
> }
>
> #[no_mangle]
> pub extern "C" fn pre_hook(input_ptr: u32, input_len: u32) -> u64 {
>     let input_str = read_string(input_ptr, input_len);
>
>     let input: PreHookInput = match serde_json::from_str(&input_str) {
>         Ok(i) => i,
>         Err(e) => {
>             let output = PreHookOutput {
>                 error: format!("Parse error: {}", e),
>                 ..Default::default()
>             };
>             return write_string(&serde_json::to_string(&output).unwrap());
>         }
>     };
>
>     let mut context = input.context;
>     context.insert("from-pre-hook".to_string(), serde_json::json!("rust-wasm"));
>
>     let output = PreHookOutput {
>         context,
