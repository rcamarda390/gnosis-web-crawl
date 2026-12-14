---
title: "Writing WASM Plugins (Deprecated): Getting Started (cont. 7)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing WASM Plugins (Deprecated): Getting Started (cont. 7)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin-4.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-wasm-plugin-6.md
---

# Writing WASM Plugins (Deprecated)

> Source: https://docs.getbifrost.ai/plugins/writing-wasm-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing WASM Plugins (Deprecated): Getting Started (cont. 7).

## Getting Started (cont. 7)

> // PreHookOutput represents the output from pre_hook
> type PreHookOutput struct {
> 	Context         map[string]interface{} json:"context"
> 	Request         json.RawMessage        json:"request,omitempty"
> 	ShortCircuit    json.RawMessage        json:"short_circuit,omitempty"
> 	HasShortCircuit bool                   json:"has_short_circuit"
> 	Error           string                 json:"error"
> }
>
> //export pre_hook
> func pre_hook(inputPtr, inputLen uint32) uint64 {
> 	inputData := readInput(inputPtr, inputLen)
>
> 	var input PreHookInput
> 	if err := json.Unmarshal(inputData, &input); err != nil {
> 		output := PreHookOutput{Error: err.Error()}
> 		data, _ := json.Marshal(output)
> 		return writeBytes(data)
> 	}
>
> 	// Add custom context value
> 	input.Context["from-pre-hook"] = "wasm-plugin"
>
> 	// Pass through
> 	output := PreHookOutput{
> 		Context:         input.Context,
> 		Request:         input.Request,
> 		HasShortCircuit: false,
> 	}
>
> 	data, _ := json.Marshal(output)
> 	return writeBytes(data)
> }
>
> // PostHookInput represents the input to post_hook
> type PostHookInput struct {
> 	Context  map[string]interface{} json:"context"
> 	Response json.RawMessage        json:"response"
> 	Error    json.RawMessage        json:"error"
> 	HasError bool                   json:"has_error"
> }
>
> // PostHookOutput represents the output from post_hook
> type PostHookOutput struct {
> 	Context   map[string]interface{} json:"context"
> 	Response  json.RawMessage        json:"response,omitempty"
> 	Error     json.RawMessage        json:"error,omitempty"
> 	HasError  bool                   json:"has_error"
> 	HookError string                 json:"hook_error"
> }
>
> //export post_hook
> func post_hook(inputPtr, inputLen uint32) uint64 {
> 	inputData := readInput(inputPtr, inputLen)
>
> 	var input PostHookInput
> 	if err := json.Unmarshal(inputData, &input); err != nil {
> 		output := PostHookOutput{HookError: err.Error()}

## Getting Started (cont. 8)

> 		data, _ := json.Marshal(output)
> 		return writeBytes(data)
> 	}
>
> 	// Add custom context value
> 	input.Context["from-post-hook"] = "wasm-plugin"
>
> 	// Pass through
> 	output := PostHookOutput{
> 		Context:  input.Context,
> 		Response: input.Response,
> 		Error:    input.Error,
> 		HasError: input.HasError,
> 	}
>
> 	data, _ := json.Marshal(output)
> 	return writeBytes(data)
> }
>
> //export cleanup
> func cleanup() int32 {
> 	return 0 // Success
> }
>
> func main() {}
> ```
>
> ### Step 4: Build
>
> ```bash theme={null}
> tinygo build -o build/plugin.wasm -target=wasi -scheduler=none .
> ```
>
> Or create a Makefile:
>
> ```makefile theme={null}
> build:
> 	@mkdir -p build
> 	GOWORK=off tinygo build -o build/plugin.wasm -target=wasi -scheduler=none .
>
> clean:
> 	@rm -rf build
> ```
>
> Output: build/plugin.wasm
