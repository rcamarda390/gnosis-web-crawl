---
title: "Writing WASM Plugins (Deprecated)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing WASM Plugins (Deprecated)."
relates_to: ["bifrost-plugins-writing-wasm-plugin-2"]
---

# Writing WASM Plugins (Deprecated)

> Source: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing WASM Plugins (Deprecated).

> Deprecated WebAssembly plugin guide. Use native Go plugins today; webhook-based plugins are planned as the next cross-language extension path.

<Warning>
  **Deprecated**

  WASM custom plugins are deprecated. Existing WASM plugins can continue to run where supported, but new plugin development should use native Go plugins. We are adding support for webhook-based plugins as the next cross-language extension path.
</Warning>

## Overview

WebAssembly (WASM) plugins offer a powerful alternative to native Go plugins, providing cross-platform compatibility and sandboxed execution. Unlike native `.so` plugins, WASM plugins:

* **Run anywhere** - Single `.wasm` binary works on any OS/architecture
* **No version matching** - No need to match Go versions or dependency versions
* **Sandboxed execution** - WASM provides memory-safe, isolated execution
* **Multi-language support** - Write plugins in TypeScript, Go, Rust, or any WASM-compatible language

## Plugin Interface

All WASM plugins must export these functions:

| Export | Signature | Description |
| - | - | - |
| `malloc` | `(size: u32) -> u32` | Allocate memory for host to write data |
| `free` | `(ptr: u32)` or `(ptr: u32, size: u32)` | Free allocated memory (Rust requires size for dealloc) |
| `get_name` | `() -> u64` | Returns packed ptr+len of plugin name |
| `init` | `(config_ptr, config_len: u32) -> i32` | Initialize with config (0 = success) |
| `http_pre_hook` | `(input_ptr, input_len: u32) -> u64` | HTTP transport pre-hook (request interception) |
| `http_post_hook` | `(input_ptr, input_len: u32) -> u64` | HTTP transport post-hook (non-streaming response interception) |
| `http_stream_chunk_hook` | `(input_ptr, input_len: u32) -> u64` | HTTP streaming chunk hook (per-chunk interception for streaming responses) |
| `pre_hook` | `(input_ptr, input_len: u32) -> u64` | Pre-request hook |
| `post_hook` | `(input_ptr, input_len: u32) -> u64` | Post-response hook |
| `cleanup` | `() -> i32` | Cleanup resources (0 = success) |

### Return Value Format

Functions returning data use a packed `u64` format:

* **Upper 32 bits**: pointer to data in WASM memory
* **Lower 32 bits**: length of data

### Data Exchange

All complex data is exchanged as JSON strings. The host allocates memory using `malloc`, writes JSON data, and passes pointers to the plugin functions.

<Note>
  The WASM contract is one-way: the host calls into your exports and passes JSON, and your plugin returns JSON. There are no host functions to call back into, so the request context accessors available to Go plugins - such as `ctx.GetModelInfo` and `ctx.CalculateCost` - are not reachable from WASM. A WASM plugin sees only what arrives in its hook input payload. If you need model pricing or capability lookups inside the plugin, write a [Go plugin](./writing-go-plugin) instead.
</Note>

## Getting Started

Choose your preferred language:

<Tabs>
  <Tab title="TypeScript">
    ### Prerequisites

    Install Node.js (v18+) for AssemblyScript compilation:

    **macOS:**

    ```bash theme={null}
    brew install node
    ```

    **Linux (Ubuntu/Debian):**

    ```bash theme={null}
    curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
    sudo apt install -y nodejs
    ```

    ### Project Structure

    ```
    my-wasm-plugin/
    ├── assembly/
    │   ├── index.ts       # Plugin implementation
    │   ├── memory.ts      # Memory management utilities
    │   ├── types.ts       # Type definitions
    │   └── tsconfig.json  # AssemblyScript config
    ├── package.json
    └── Makefile
    ```

    ### Step 1: Initialize Project

    ```bash theme={null}
    mkdir my-wasm-plugin && cd my-wasm-plugin
    npm init -y
    npm install --save-dev assemblyscript json-as
    npx asinit .
    ```

    ### Step 2: Implement the Plugin

    Create `assembly/index.ts`:
