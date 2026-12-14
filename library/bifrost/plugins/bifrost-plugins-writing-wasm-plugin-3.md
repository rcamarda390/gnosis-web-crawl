---
title: "Writing WASM Plugins (Deprecated): Getting Started (cont. 3)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing WASM Plugins (Deprecated): Getting Started (cont. 3)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin-2.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin-4.md
---

# Writing WASM Plugins (Deprecated)

> Source: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing WASM Plugins (Deprecated): Getting Started (cont. 3).

## Getting Started (cont. 3)

> export function http_stream_chunk_hook(inputPtr: u32, inputLen: u32): u64 {
>   const inputJson = readString(inputPtr, inputLen)
>   const input = JSON.parse<StreamChunkInput>(inputJson)
>
>   // For pass-through, return chunk unchanged with skip: false
>   // To skip a chunk, set skip: true and chunk: null
>   const output = new StreamChunkOutput()
>   output.context = input.context
>   output.chunk = input.chunk
>   output.has_chunk = true
>   output.skip = false
>   output.error = ''
>
>   return writeString(JSON.stringify(output))
> }
>
> export function pre_hook(inputPtr: u32, inputLen: u32): u64 {
>   const input = readString(inputPtr, inputLen)
>
>   // Parse and modify as needed
>   // For pass-through, return with has_short_circuit: false
>   const output = '{"context":{},"request":null,"short_circuit":null,"has_short_circuit":false,"error":""}'
>
>   return writeString(output)
> }
>
> export function post_hook(inputPtr: u32, inputLen: u32): u64 {
>   const input = readString(inputPtr, inputLen)
>
>   // Parse and modify as needed
>   // For pass-through, return with has_error matching input
>   const output = '{"context":{},"response":null,"error":null,"has_error":false,"hook_error":""}'
>
>   return writeString(output)
> }
>
> export function cleanup(): i32 {
>   pluginConfig = ''
>   return 0 // Success
> }
> ```
>
> ### Step 3: Build
>
> Add to package.json:
>
> ```json theme={null}
> {
>   "scripts": {
>     "build": "asc assembly/index.ts -o build/plugin.wasm --runtime stub --optimize"
>   }
> }
> ```
>
> Build:
>
> ```bash theme={null}
> npm run build
> ```
>
> Output: build/plugin.wasm

## Getting Started (cont. 4)

> [tab] Go (TinyGo)
>
> ### Prerequisites
>
> Install TinyGo for WASM compilation:
>
> macOS:
>
> ```bash theme={null}
> brew install tinygo
> ```
>
> Linux (Ubuntu/Debian):
>
> ```bash theme={null}
> wget https://github.com/tinygo-org/tinygo/releases/download/v0.32.0/tinygo_0.32.0_amd64.deb
> sudo dpkg -i tinygo_0.32.0_amd64.deb
> ```
>
> ### Project Structure
>
> ```
> my-wasm-plugin/
> ├── main.go        # Plugin implementation
> ├── memory.go      # Memory management utilities
> ├── types.go       # Type definitions
> ├── go.mod
> └── Makefile
> ```
>
> ### Step 1: Initialize Project
>
> ```bash theme={null}
> mkdir my-wasm-plugin && cd my-wasm-plugin
> go mod init github.com/yourusername/my-wasm-plugin
> ```
>
> ### Step 2: Implement Memory Management
>
> Create memory.go:
>
> ```go theme={null}
> package main
>
> import "unsafe"
>
> var heap = make([]byte, 1024*1024) // 1MB heap
> var heapOffset uint32 = 0
>
> //export plugin_malloc
> func plugin_malloc(size uint32) uint32 {
> 	ptr := heapOffset
> 	heapOffset += size
> 	return ptr
> }
>
> //export plugin_free
> func plugin_free(ptr uint32) {
> 	// Simple allocator - no-op
> }
>
> func readInput(ptr, length uint32) []byte {
> 	if length == 0 {
> 		return nil
> 	}
> 	data := make([]byte, length)
> 	for i := uint32(0); i < length; i++ {
> 		data[i] = *(*byte)(unsafe.Pointer(uintptr(ptr + i)))
> 	}
> 	return data
> }
>
> func writeBytes(data []byte) uint64 {
> 	ptr := plugin_malloc(uint32(len(data)))
> 	for i, b := range data {
> 		*(*byte)(unsafe.Pointer(uintptr(ptr + uint32(i)))) = b
> 	}
> 	// Pack pointer (upper 32 bits) and length (lower 32 bits)
> 	return (uint64(ptr) << 32) | uint64(len(data))
> }
> ```
>
> ### Step 3: Implement the Plugin
>
> Create main.go:
>
> ```go theme={null}
> package main
>
> import (
> 	"encoding/json"
> )
>
> //export get_name
> func get_name() uint64 {
> 	return writeBytes([]byte("my-go-wasm-plugin"))
> }
>
> //export init
> func init_plugin(configPtr, configLen uint32) int32 {
