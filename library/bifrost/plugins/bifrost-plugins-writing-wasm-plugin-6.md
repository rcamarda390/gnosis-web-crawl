---
title: "Writing WASM Plugins (Deprecated): Getting Started (cont. 9)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing WASM Plugins (Deprecated): Getting Started (cont. 9)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin-5.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin-7.md
---

# Writing WASM Plugins (Deprecated)

> Source: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing WASM Plugins (Deprecated): Getting Started (cont. 9).

## Getting Started (cont. 9)

> [tab] Rust
>
> ### Prerequisites
>
> Install Rust and add the WASM target:
>
> ```bash theme={null}
> # Install Rust (if not already installed)
> curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
>
> # Add WASM target
> rustup target add wasm32-unknown-unknown
> ```
>
> Optional - Install wasm-opt for smaller binaries:
>
> ```bash theme={null}
> # macOS
> brew install binaryen
>
> # Linux
> apt install binaryen
> ```
>
> ### Project Structure
>
> ```
> my-wasm-plugin/
> ├── src/
> │   ├── lib.rs       # Plugin implementation
> │   ├── memory.rs    # Memory management
> │   └── types.rs     # Type definitions
> ├── Cargo.toml
> └── Makefile
> ```
>
> ### Step 1: Initialize Project
>
> ```bash theme={null}
> cargo new --lib my-wasm-plugin
> cd my-wasm-plugin
> ```
>
> Update Cargo.toml:
>
> ```toml theme={null}
> [package]
> name = "my-wasm-plugin"
> version = "0.1.0"
> edition = "2021"
>
> [lib]
> crate-type = ["cdylib"]
>
> [dependencies]
> serde = { version = "1.0", features = ["derive"] }
> serde_json = "1.0"
>
> [profile.release]
> opt-level = "s"
> lto = true
> ```
>
> ### Step 2: Implement Memory Management
>
> Create src/memory.rs:
>
> ```rust theme={null}
> use std::alloc::{alloc, dealloc, Layout};
>
> #[no_mangle]
> pub extern "C" fn malloc(size: u32) -> u32 {
>     let layout = Layout::from_size_align(size as usize, 1).unwrap();
>     unsafe { alloc(layout) as u32 }
> }
>
> #[no_mangle]
> pub extern "C" fn free(ptr: u32, size: u32) {
>     let layout = Layout::from_size_align(size as usize, 1).unwrap();
>     unsafe { dealloc(ptr as *mut u8, layout) }
> }
>
> pub fn read_string(ptr: u32, len: u32) -> String {
>     let slice = unsafe {
>         std::slice::from_raw_parts(ptr as *const u8, len as usize)
>     };
>     String::from_utf8_lossy(slice).to_string()
> }
>
> pub fn write_string(s: &str) -> u64 {
>     let bytes = s.as_bytes();
>     let ptr = malloc(bytes.len() as u32);
>     unsafe {
>         std::ptr::copy_nonoverlapping(

## Getting Started (cont. 10)

>             bytes.as_ptr(),
>             ptr as *mut u8,
>             bytes.len()
>         );
>     }
>     // Pack pointer (upper 32 bits) and length (lower 32 bits)
>     ((ptr as u64) << 32) | (bytes.len() as u64)
> }
> ```
>
> ### Step 3: Implement the Plugin
>
> Create src/lib.rs:
>
> ```rust theme={null}
> mod memory;
>
> use memory::{read_string, write_string};
> use serde::{Deserialize, Serialize};
> use std::collections::HashMap;
>
> // Plugin configuration storage
> static mut CONFIG: Option<String> = None;
>
> #[no_mangle]
> pub extern "C" fn get_name() -> u64 {
>     write_string("my-rust-wasm-plugin")
> }
>
> #[no_mangle]
> pub extern "C" fn init(config_ptr: u32, config_len: u32) -> i32 {
>     let config = read_string(config_ptr, config_len);
>     unsafe { CONFIG = Some(config); }
>     0 // Success
> }
>
> #[derive(Deserialize)]
> struct HTTPPreHookInput {
>     context: HashMap<String, serde_json::Value>,
>     request: serde_json::Value,
> }
>
> #[derive(Serialize, Default)]
> struct HTTPPreHookOutput {
>     context: HashMap<String, serde_json::Value>,
>     #[serde(skip_serializing_if = "Option::is_none")]
>     request: Option<serde_json::Value>,
>     #[serde(skip_serializing_if = "Option::is_none")]
>     response: Option<serde_json::Value>,
>     has_response: bool,
>     error: String,
> }
>
> #[no_mangle]
> pub extern "C" fn http_pre_hook(input_ptr: u32, input_len: u32) -> u64 {
>     let input_str = read_string(input_ptr, input_len);
>
>     let input: HTTPPreHookInput = match serde_json::from_str(&input_str) {
>         Ok(i) => i,
>         Err(e) => {
>             let output = HTTPPreHookOutput {
>                 error: format!("Parse error: {}", e),
>                 ..Default::default()
>             };
>             return write_string(&serde_json::to_string(&output).unwrap());
>         }
>     };
>
>     let mut context = input.context;
>     context.insert("from-http-pre".to_string(), serde_json::json!("rust-wasm"));
>
