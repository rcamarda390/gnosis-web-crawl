---
title: "Writing WASM Plugins (Deprecated): Getting Started (cont. 7)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing WASM Plugins (Deprecated): Getting Started (cont. 7)."
relates_to: ["bifrost-plugins-writing-wasm-plugin", "bifrost-plugins-writing-wasm-plugin-5", "bifrost-plugins-writing-wasm-plugin-7"]
---

# Writing WASM Plugins (Deprecated)

> Source: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing WASM Plugins (Deprecated): Getting Started (cont. 7).

## Getting Started (cont. 7)

    ```rust theme={null}
    mod memory;

    use memory::{read_string, write_string};
    use serde::{Deserialize, Serialize};
    use std::collections::HashMap;

    // Plugin configuration storage
    static mut CONFIG: Option<String> = None;

    #[no_mangle]
    pub extern "C" fn get_name() -> u64 {
        write_string("my-rust-wasm-plugin")
    }

    #[no_mangle]
    pub extern "C" fn init(config_ptr: u32, config_len: u32) -> i32 {
        let config = read_string(config_ptr, config_len);
        unsafe { CONFIG = Some(config); }
        0 // Success
    }

    #[derive(Deserialize)]
    struct HTTPPreHookInput {
        context: HashMap<String, serde_json::Value>,
        request: serde_json::Value,
    }

    #[derive(Serialize, Default)]
    struct HTTPPreHookOutput {
        context: HashMap<String, serde_json::Value>,
        #[serde(skip_serializing_if = "Option::is_none")]
        request: Option<serde_json::Value>,
        #[serde(skip_serializing_if = "Option::is_none")]
        response: Option<serde_json::Value>,
        has_response: bool,
        error: String,
    }

    #[no_mangle]
    pub extern "C" fn http_pre_hook(input_ptr: u32, input_len: u32) -> u64 {
        let input_str = read_string(input_ptr, input_len);

        let input: HTTPPreHookInput = match serde_json::from_str(&input_str) {
            Ok(i) => i,
            Err(e) => {
                let output = HTTPPreHookOutput {
                    error: format!("Parse error: {}", e),
                    ..Default::default()
                };
                return write_string(&serde_json::to_string(&output).unwrap());
            }
        };

        let mut context = input.context;
        context.insert("from-http-pre".to_string(), serde_json::json!("rust-wasm"));

        let output = HTTPPreHookOutput {
            context,
            request: Some(input.request),
            has_response: false,
            ..Default::default()
        };

        write_string(&serde_json::to_string(&output).unwrap())
    }

    #[derive(Deserialize)]
    struct HTTPPostHookInput {
        context: HashMap<String, serde_json::Value>,
        request: serde_json::Value,
        response: serde_json::Value,
    }

    #[derive(Serialize, Default)]
    struct HTTPPostHookOutput {
        context: HashMap<String, serde_json::Value>,
        error: String,
    }

    #[no_mangle]
    pub extern "C" fn http_post_hook(input_ptr: u32, input_len: u32) -> u64 {
        let input_str = read_string(input_ptr, input_len);

        let input: HTTPPostHookInput = match serde_json::from_str(&input_str) {
            Ok(i) => i,
            Err(e) => {
                let output = HTTPPostHookOutput {
                    error: format!("Parse error: {}", e),
                    ..Default::default()
                };
                return write_string(&serde_json::to_string(&output).unwrap());
            }
        };

        let mut context = input.context;
        context.insert("from-http-post".to_string(), serde_json::json!("rust-wasm"));

        let output = HTTPPostHookOutput {
            context,
            error: String::new(),
        };

        write_string(&serde_json::to_string(&output).unwrap())
    }

    #[derive(Deserialize)]
    struct HTTPStreamChunkHookInput {
        context: HashMap<String, serde_json::Value>,
        request: serde_json::Value,
        chunk: String, // base64-encoded chunk
    }

    #[derive(Serialize, Default)]
    struct HTTPStreamChunkHookOutput {
        context: HashMap<String, serde_json::Value>,
        #[serde(skip_serializing_if = "Option::is_none")]
        chunk: Option<String>, // base64-encoded chunk, None to skip
        has_chunk: bool,
        skip: bool,
        error: String,
    }

    #[no_mangle]
    pub extern "C" fn http_stream_chunk_hook(input_ptr: u32, input_len: u32) -> u64 {
        let input_str = read_string(input_ptr, input_len);

        let input: HTTPStreamChunkHookInput = match serde_json::from_str(&input_str) {
            Ok(i) => i,
            Err(e) => {
                let output = HTTPStreamChunkHookOutput {
                    error: format!("Parse error: {}", e),
                    ..Default::default()
                };
                return write_string(&serde_json::to_string(&output).unwrap());
            }
        };

        // Pass through chunk unchanged
        let output = HTTPStreamChunkHookOutput {
            context: input.context,
            chunk: Some(input.chunk),
            has_chunk: true,
            skip: false,
            error: String::new(),
        };

        write_string(&serde_json::to_string(&output).unwrap())
    }

    #[derive(Deserialize)]
    struct PreHookInput {
        context: HashMap<String, serde_json::Value>,
        request: serde_json::Value,
    }

    #[derive(Serialize, Default)]
    struct PreHookOutput {
        context: HashMap<String, serde_json::Value>,
        #[serde(skip_serializing_if = "Option::is_none")]
        request: Option<serde_json::Value>,
        #[serde(skip_serializing_if = "Option::is_none")]
        short_circuit: Option<serde_json::Value>,
        has_short_circuit: bool,
        error: String,
    }

    #[no_mangle]
    pub extern "C" fn pre_hook(input_ptr: u32, input_len: u32) -> u64 {
        let input_str = read_string(input_ptr, input_len);

        let input: PreHookInput = match serde_json::from_str(&input_str) {
            Ok(i) => i,
            Err(e) => {
                let output = PreHookOutput {
                    error: format!("Parse error: {}", e),
                    ..Default::default()
                };
                return write_string(&serde_json::to_string(&output).unwrap());
            }
        };

        let mut context = input.context;
        context.insert("from-pre-hook".to_string(), serde_json::json!("rust-wasm"));

        let output = PreHookOutput {
            context,
            request: Some(input.request),
            has_short_circuit: false,
            ..Default::default()
        };

        write_string(&serde_json::to_string(&output).unwrap())
    }

    #[derive(Deserialize)]
    struct PostHookInput {
        context: HashMap<String, serde_json::Value>,
        response: serde_json::Value,
        error: serde_json::Value,
        has_error: bool,
    }

    #[derive(Serialize, Default)]
    struct PostHookOutput {
        context: HashMap<String, serde_json::Value>,
        #[serde(skip_serializing_if = "Option::is_none")]
        response: Option<serde_json::Value>,
        #[serde(skip_serializing_if = "Option::is_none")]
        error: Option<serde_json::Value>,
        has_error: bool,
        hook_error: String,
    }

    #[no_mangle]
    pub extern "C" fn post_hook(input_ptr: u32, input_len: u32) -> u64 {
        let input_str = read_string(input_ptr, input_len);

        let input: PostHookInput = match serde_json::from_str(&input_str) {
            Ok(i) => i,
            Err(e) => {
                let output = PostHookOutput {
                    hook_error: format!("Parse error: {}", e),
                    ..Default::default()
                };
                return write_string(&serde_json::to_string(&output).unwrap());
            }
        };

        let mut context = input.context;
        context.insert("from-post-hook".to_string(), serde_json::json!("rust-wasm"));

        let output = PostHookOutput {
            context,
            response: Some(input.response),
            error: Some(input.error),
            has_error: input.has_error,
            hook_error: String::new(),
        };

        write_string(&serde_json::to_string(&output).unwrap())
    }

    #[no_mangle]
    pub extern "C" fn cleanup() -> i32 {
        unsafe { CONFIG = None; }
        0 // Success
    }
    ```
