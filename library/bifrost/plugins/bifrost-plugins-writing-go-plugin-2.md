---
title: "Writing Go Plugins: Step 2: Implement the Plugin Interface (cont. 2)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing Go Plugins: Step 2: Implement the Plugin Interface (cont. 2)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-3.md
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing Go Plugins: Step 2: Implement the Plugin Interface (cont. 2).

## Step 2: Implement the Plugin Interface (cont. 2)

> 	if val := ctx.Value(schemas.BifrostContextKey("my-plugin-key")); val != nil {
> 		fmt.Printf("Context value: %v\n", val)
> 	}
>
> 	// Return nil to continue, or return error to short-circuit
> 	return nil
> }
>
> // HTTPTransportResponseHeadersHook runs once at the last safe point before headers
> // are committed. Use it for headers that must also be present on streaming responses.
> func HTTPTransportResponseHeadersHook(ctx *schemas.BifrostContext, req *schemas.HTTPRequest, resp *schemas.HTTPResponseMetadata) error {
> 	resp.SetHeader("x-processed-by", "my-plugin")
> 	return nil
> }
>
> // HTTPTransportStreamChunkHook intercepts streaming chunks BEFORE they're sent to the client
> // Modify chunk or return nil to skip. Called in reverse order of pre-hooks.
> // Only called for STREAMING responses when using HTTP transport (bifrost-http)
> func HTTPTransportStreamChunkHook(ctx *schemas.BifrostContext, req *schemas.HTTPRequest, chunk *schemas.BifrostStreamChunk) (*schemas.BifrostStreamChunk, error) {
> 	ctx.Log(schemas.LogLevelInfo, "HTTPTransportStreamChunkHook called")
>
> 	// chunk is a typed struct containing one of:
> 	// - BifrostTextCompletionResponse (text completion streaming)
> 	// - BifrostChatResponse (chat completion streaming)
> 	// - BifrostResponsesStreamResponse (responses API streaming)
> 	// - BifrostSpeechStreamResponse (speech synthesis streaming)
> 	// - BifrostTranscriptionStreamResponse (transcription streaming)
> 	// - BifrostImageGenerationStreamResponse (image generation streaming)
> 	// - BifrostError (error during streaming)
>
> 	// Return chunk unchanged to pass through
> 	return chunk, nil
>
> 	// Or return nil to skip/filter this chunk:
> 	// return nil, nil
>
> 	// Or return modified chunk:
> 	// modifiedChunk := &schemas.BifrostStreamChunk{BifrostChatResponse: ...}
> 	// return modifiedChunk, nil
> }
>
>
> // PreRequestHook is called once per top-level request (NOT per fallback attempt).

## Step 2: Implement the Plugin Interface (cont. 3)

> // This is the routing phase — use it for provider/model/fallback decisions.
> // Mutations to req.Provider/req.Model/req.Fallbacks commit and propagate to every attempt.
> // Errors are non-blocking (logged + skipped).
> func PreRequestHook(ctx *schemas.BifrostContext, req *schemas.BifrostRequest) error {
> 	ctx.Log(schemas.LogLevelInfo, "PreRequestHook called")
> 	// Plugins that don't participate in routing should just return nil
> 	return nil
> }
>
> // PreLLMHook is called before the request is sent to the provider
> // This is where you can modify requests or short-circuit the flow
> func PreLLMHook(ctx *schemas.BifrostContext, req *schemas.BifrostRequest) (*schemas.BifrostRequest, *schemas.LLMPluginShortCircuit, error) {
> 	ctx.Log(schemas.LogLevelInfo, "PreLLMHook called")
> 	// Modify the request or return a short-circuit to skip provider call
> 	return req, nil, nil
> }
>
> // PostLLMHook is called after receiving a response from the provider
> // This is where you can modify responses or handle errors
> func PostLLMHook(ctx *schemas.BifrostContext, resp *schemas.BifrostResponse, bifrostErr *schemas.BifrostError) (*schemas.BifrostResponse, *schemas.BifrostError, error) {
> 	ctx.Log(schemas.LogLevelInfo, "PostLLMHook called")
> 	// Modify the response or error before returning to caller
> 	return resp, bifrostErr, nil
> }
>
> // Cleanup is called when Bifrost shuts down
> func Cleanup() error {
> 	fmt.Println("Cleanup called")
> 	// Clean up resources (close connections, flush buffers, etc.)
> 	return nil
> }
> ```
>
> > [!NOTE]
> >
> > This skeleton only shows the LLM and HTTP transport hooks. Plugins that need to intercept the MCP gateway (per-tool-call governance, transport-setup mutation) can also export PreMCPHook / PostMCPHook / PreMCPConnectionHook / PostMCPConnectionHook — see MCP plugin hooks overview below.
