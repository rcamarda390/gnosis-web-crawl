---
title: "Writing WASM Plugins (Deprecated): Getting Started (cont. 5)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing WASM Plugins (Deprecated): Getting Started (cont. 5)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin-3.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin-5.md
---

# Writing WASM Plugins (Deprecated)

> Source: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing WASM Plugins (Deprecated): Getting Started (cont. 5).

## Getting Started (cont. 5)

> 	if configLen > 0 {
> 		configData := readInput(configPtr, configLen)
> 		// Parse and store config as needed
> 		_ = configData
> 	}
> 	return 0 // Success
> }
>
> // HTTPPreHookInput represents the input to http_pre_hook
> type HTTPPreHookInput struct {
> 	Context map[string]interface{} json:"context"
> 	Request json.RawMessage        json:"request"
> }
>
> // HTTPPreHookOutput represents the output from http_pre_hook
> type HTTPPreHookOutput struct {
> 	Context     map[string]interface{} json:"context"
> 	Request     json.RawMessage        json:"request,omitempty"
> 	Response    json.RawMessage        json:"response,omitempty"
> 	HasResponse bool                   json:"has_response"
> 	Error       string                 json:"error"
> }
>
> //export http_pre_hook
> func http_pre_hook(inputPtr, inputLen uint32) uint64 {
> 	inputData := readInput(inputPtr, inputLen)
>
> 	var input HTTPPreHookInput
> 	if err := json.Unmarshal(inputData, &input); err != nil {
> 		output := HTTPPreHookOutput{Error: err.Error()}
> 		data, _ := json.Marshal(output)
> 		return writeBytes(data)
> 	}
>
> 	// Add custom context value
> 	input.Context["from-http-pre"] = "wasm-plugin"
>
> 	// Pass through
> 	output := HTTPPreHookOutput{
> 		Context:     input.Context,
> 		Request:     input.Request,
> 		HasResponse: false,
> 	}
>
> 	data, _ := json.Marshal(output)
> 	return writeBytes(data)
> }
>
> // HTTPPostHookInput represents the input to http_post_hook
> type HTTPPostHookInput struct {
> 	Context  map[string]interface{} json:"context"
> 	Request  json.RawMessage        json:"request"
> 	Response json.RawMessage        json:"response"
> }
>
> // HTTPPostHookOutput represents the output from http_post_hook
> type HTTPPostHookOutput struct {
> 	Context map[string]interface{} json:"context"
> 	Error   string                 json:"error"
> }
>
> //export http_post_hook
> func http_post_hook(inputPtr, inputLen uint32) uint64 {
> 	inputData := readInput(inputPtr, inputLen)
>

## Getting Started (cont. 6)

> 	var input HTTPPostHookInput
> 	if err := json.Unmarshal(inputData, &input); err != nil {
> 		output := HTTPPostHookOutput{Error: err.Error()}
> 		data, _ := json.Marshal(output)
> 		return writeBytes(data)
> 	}
>
> 	// Add custom context value
> 	input.Context["from-http-post"] = "wasm-plugin"
>
> 	// Pass through
> 	output := HTTPPostHookOutput{
> 		Context: input.Context,
> 	}
>
> 	data, _ := json.Marshal(output)
> 	return writeBytes(data)
> }
>
> // HTTPStreamChunkHookInput represents the input to http_stream_chunk_hook
> type HTTPStreamChunkHookInput struct {
> 	Context map[string]interface{} json:"context"
> 	Request json.RawMessage        json:"request"
> 	Chunk   json.RawMessage        json:"chunk" // BifrostStreamChunk JSON
> }
>
> // HTTPStreamChunkHookOutput represents the output from http_stream_chunk_hook
> type HTTPStreamChunkHookOutput struct {
> 	Context  map[string]interface{} json:"context"
> 	Chunk    json.RawMessage        json:"chunk,omitempty" // BifrostStreamChunk JSON, nil to skip
> 	HasChunk bool                   json:"has_chunk"
> 	Skip     bool                   json:"skip"
> 	Error    string                 json:"error"
> }
>
> //export http_stream_chunk_hook
> func http_stream_chunk_hook(inputPtr, inputLen uint32) uint64 {
> 	inputData := readInput(inputPtr, inputLen)
>
> 	var input HTTPStreamChunkHookInput
> 	if err := json.Unmarshal(inputData, &input); err != nil {
> 		output := HTTPStreamChunkHookOutput{Error: err.Error()}
> 		data, _ := json.Marshal(output)
> 		return writeBytes(data)
> 	}
>
> 	// Pass through chunk unchanged
> 	output := HTTPStreamChunkHookOutput{
> 		Context:  input.Context,
> 		Chunk:    input.Chunk,
> 		HasChunk: true,
> 		Skip:     false,
> 	}
>
> 	data, _ := json.Marshal(output)
> 	return writeBytes(data)
> }
>
> // PreHookInput represents the input to pre_hook
> type PreHookInput struct {
> 	Context map[string]interface{} json:"context"
> 	Request json.RawMessage        json:"request"
> }
>
