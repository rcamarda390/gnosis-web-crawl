---
title: "Writing WASM Plugins (Deprecated): Getting Started (cont. 1)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing WASM Plugins (Deprecated): Getting Started (cont. 1)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin-3.md
---

# Writing WASM Plugins (Deprecated)

> Source: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing WASM Plugins (Deprecated): Getting Started (cont. 1).

## Getting Started (cont. 1)

> [tab] TypeScript
>
> ### Prerequisites
>
> Install Node.js (v18+) for AssemblyScript compilation:
>
> macOS:
>
> ```bash theme={null}
> brew install node
> ```
>
> Linux (Ubuntu/Debian):
>
> ```bash theme={null}
> curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
> sudo apt install -y nodejs
> ```
>
> ### Project Structure
>
> ```
> my-wasm-plugin/
> ├── assembly/
> │   ├── index.ts       # Plugin implementation
> │   ├── memory.ts      # Memory management utilities
> │   ├── types.ts       # Type definitions
> │   └── tsconfig.json  # AssemblyScript config
> ├── package.json
> └── Makefile
> ```
>
> ### Step 1: Initialize Project
>
> ```bash theme={null}
> mkdir my-wasm-plugin && cd my-wasm-plugin
> npm init -y
> npm install --save-dev assemblyscript json-as
> npx asinit .
> ```
>
> ### Step 2: Implement the Plugin
>
> Create assembly/index.ts:
>
> ```typescript theme={null}
> import { JSON } from 'json-as'
>
> // Memory management (simplified)
> let heap: ArrayBuffer = new ArrayBuffer(65536)
> let heapOffset: u32 = 0
>
> export function malloc(size: u32): u32 {
>   const ptr = heapOffset
>   heapOffset += size
>   return ptr
> }
>
> export function free(ptr: u32): void {
>   // Simple allocator - no-op for free
> }
>
> function readString(ptr: u32, len: u32): string {
>   const bytes = new Uint8Array(len)
>   for (let i: u32 = 0; i < len; i++) {
>     bytes[i] = load<u8>(ptr + i)
>   }
>   return String.UTF8.decode(bytes.buffer)
> }
>
> function writeString(str: string): u64 {
>   const encoded = String.UTF8.encode(str)
>   const bytes = Uint8Array.wrap(encoded)
>   const ptr = malloc(bytes.length)
>   for (let i = 0; i < bytes.length; i++) {
>     store<u8>(ptr + i, bytes[i])
>   }
>   // Pack pointer (upper 32 bits) and length (lower 32 bits)
>   return (u64(ptr) << 32) | u64(bytes.length)
> }
>
> // Plugin configuration
> let pluginConfig: string = ''
>
> export function get_name(): u64 {
>   return writeString('my-typescript-wasm-plugin')
> }

## Getting Started (cont. 2)

>
> export function init(configPtr: u32, configLen: u32): i32 {
>   pluginConfig = readString(configPtr, configLen)
>   return 0 // Success
> }
>
> export function http_pre_hook(inputPtr: u32, inputLen: u32): u64 {
>   const input = readString(inputPtr, inputLen)
>
>   // Parse and modify as needed
>   // For pass-through, return the input with has_response: false
>   const output = '{"context":{},"request":null,"response":null,"has_response":false,"error":""}'
>
>   return writeString(output)
> }
>
> export function http_post_hook(inputPtr: u32, inputLen: u32): u64 {
>   const input = readString(inputPtr, inputLen)
>
>   // Parse input which includes both request and response
>   // For pass-through, just return context and empty error
>   const output = '{"context":{},"error":""}'
>
>   return writeString(output)
> }
>
> // Input structure for http_stream_chunk_hook
> @json
> class StreamChunkInput {
>   context: JSON.Obj = new JSON.Obj()
>   request: JSON.Raw = new JSON.Raw('null')
>   chunk: JSON.Raw = new JSON.Raw('null') // BifrostStreamChunk as JSON (see below)
> }
>
> // Output structure for http_stream_chunk_hook
> @json
> class StreamChunkOutput {
>   context: JSON.Obj = new JSON.Obj()
>   chunk: JSON.Raw = new JSON.Raw('null') // BifrostStreamChunk as JSON, or null to skip
>   has_chunk: bool = false
>   skip: bool = false
>   error: string = ''
> }
>
> // BifrostStreamChunk is one of: BifrostChatResponse, BifrostTextCompletionResponse,
> // BifrostResponsesStreamResponse, BifrostSpeechStreamResponse, BifrostTranscriptionStreamResponse,
> // BifrostImageGenerationStreamResponse, or BifrostError.
> // For chat completions, the chunk JSON looks like:
> // {
> //   "id": "chatcmpl-xxx",
> //   "object": "chat.completion.chunk",
> //   "created": 1234567890,
> //   "model": "gpt-4",
> //   "choices": [{"index": 0, "delta": {"content": "Hello"}, "finish_reason": null}],
> //   ...
> // }
>
