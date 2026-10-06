---
title: "Writing WASM Plugins (Deprecated): Getting Started (cont. 5)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing WASM Plugins (Deprecated): Getting Started (cont. 5)."
relates_to: ["bifrost-plugins-writing-wasm-plugin", "bifrost-plugins-writing-wasm-plugin-4", "bifrost-plugins-writing-wasm-plugin-6"]
---

# Writing WASM Plugins (Deprecated)

> Source: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing WASM Plugins (Deprecated): Getting Started (cont. 5).

## Getting Started (cont. 5)

    ### Step 4: Build

    ```bash theme={null}
    tinygo build -o build/plugin.wasm -target=wasi -scheduler=none .
    ```

    Or create a `Makefile`:

    ```makefile theme={null}
    build:
    	@mkdir -p build
    	GOWORK=off tinygo build -o build/plugin.wasm -target=wasi -scheduler=none .

    clean:
    	@rm -rf build
    ```

    Output: `build/plugin.wasm`
  </Tab>

  <Tab title="Rust">
    ### Prerequisites

    Install Rust and add the WASM target:

    ```bash theme={null}
    # Install Rust (if not already installed)
    curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh

    # Add WASM target
    rustup target add wasm32-unknown-unknown
    ```

    Optional - Install `wasm-opt` for smaller binaries:

    ```bash theme={null}
    # macOS
    brew install binaryen

    # Linux
    apt install binaryen
    ```

    ### Project Structure

    ```
    my-wasm-plugin/
    ├── src/
    │   ├── lib.rs       # Plugin implementation
    │   ├── memory.rs    # Memory management
    │   └── types.rs     # Type definitions
    ├── Cargo.toml
    └── Makefile
    ```

    ### Step 1: Initialize Project

    ```bash theme={null}
    cargo new --lib my-wasm-plugin
    cd my-wasm-plugin
    ```

    Update `Cargo.toml`:

    ```toml theme={null}
    [package]
    name = "my-wasm-plugin"
    version = "0.1.0"
    edition = "2021"

    [lib]
    crate-type = ["cdylib"]

    [dependencies]
    serde = { version = "1.0", features = ["derive"] }
    serde_json = "1.0"

    [profile.release]
    opt-level = "s"
    lto = true
    ```

    ### Step 2: Implement Memory Management

    Create `src/memory.rs`:

## Getting Started (cont. 6)

    ```rust theme={null}
    use std::alloc::{alloc, dealloc, Layout};

    #[no_mangle]
    pub extern "C" fn malloc(size: u32) -> u32 {
        let layout = Layout::from_size_align(size as usize, 1).unwrap();
        unsafe { alloc(layout) as u32 }
    }

    #[no_mangle]
    pub extern "C" fn free(ptr: u32, size: u32) {
        let layout = Layout::from_size_align(size as usize, 1).unwrap();
        unsafe { dealloc(ptr as *mut u8, layout) }
    }

    pub fn read_string(ptr: u32, len: u32) -> String {
        let slice = unsafe {
            std::slice::from_raw_parts(ptr as *const u8, len as usize)
        };
        String::from_utf8_lossy(slice).to_string()
    }

    pub fn write_string(s: &str) -> u64 {
        let bytes = s.as_bytes();
        let ptr = malloc(bytes.len() as u32);
        unsafe {
            std::ptr::copy_nonoverlapping(
                bytes.as_ptr(),
                ptr as *mut u8,
                bytes.len()
            );
        }
        // Pack pointer (upper 32 bits) and length (lower 32 bits)
        ((ptr as u64) << 32) | (bytes.len() as u64)
    }
    ```

    ### Step 3: Implement the Plugin

    Create `src/lib.rs`:
