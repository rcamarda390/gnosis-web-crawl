---
title: "Writing WASM Plugins (Deprecated): Getting Started (cont. 2)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing WASM Plugins (Deprecated): Getting Started (cont. 2)."
relates_to: ["bifrost-plugins-writing-wasm-plugin", "bifrost-plugins-writing-wasm-plugin-2", "bifrost-plugins-writing-wasm-plugin-4"]
---

# Writing WASM Plugins (Deprecated)

> Source: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing WASM Plugins (Deprecated): Getting Started (cont. 2).

## Getting Started (cont. 2)

    ### Step 3: Build

    Add to `package.json`:

    ```json theme={null}
    {
      "scripts": {
        "build": "asc assembly/index.ts -o build/plugin.wasm --runtime stub --optimize"
      }
    }
    ```

    Build:

    ```bash theme={null}
    npm run build
    ```

    Output: `build/plugin.wasm`
  </Tab>

  <Tab title="Go (TinyGo)">
    ### Prerequisites

    Install TinyGo for WASM compilation:

    **macOS:**

    ```bash theme={null}
    brew install tinygo
    ```

    **Linux (Ubuntu/Debian):**

    ```bash theme={null}
    wget https://github.com/tinygo-org/tinygo/releases/download/v0.32.0/tinygo_0.32.0_amd64.deb
    sudo dpkg -i tinygo_0.32.0_amd64.deb
    ```

    ### Project Structure

    ```
    my-wasm-plugin/
    ├── main.go        # Plugin implementation
    ├── memory.go      # Memory management utilities
    ├── types.go       # Type definitions
    ├── go.mod
    └── Makefile
    ```

    ### Step 1: Initialize Project

    ```bash theme={null}
    mkdir my-wasm-plugin && cd my-wasm-plugin
    go mod init github.com/yourusername/my-wasm-plugin
    ```

    ### Step 2: Implement Memory Management

    Create `memory.go`:

## Getting Started (cont. 3)

    ```go theme={null}
    package main

    import "unsafe"

    var heap = make([]byte, 1024*1024) // 1MB heap
    var heapOffset uint32 = 0

    //export plugin_malloc
    func plugin_malloc(size uint32) uint32 {
    	ptr := heapOffset
    	heapOffset += size
    	return ptr
    }

    //export plugin_free
    func plugin_free(ptr uint32) {
    	// Simple allocator - no-op
    }

    func readInput(ptr, length uint32) []byte {
    	if length == 0 {
    		return nil
    	}
    	data := make([]byte, length)
    	for i := uint32(0); i < length; i++ {
    		data[i] = *(*byte)(unsafe.Pointer(uintptr(ptr + i)))
    	}
    	return data
    }

    func writeBytes(data []byte) uint64 {
    	ptr := plugin_malloc(uint32(len(data)))
    	for i, b := range data {
    		*(*byte)(unsafe.Pointer(uintptr(ptr + uint32(i)))) = b
    	}
    	// Pack pointer (upper 32 bits) and length (lower 32 bits)
    	return (uint64(ptr) << 32) | uint64(len(data))
    }
    ```

    ### Step 3: Implement the Plugin

    Create `main.go`:
