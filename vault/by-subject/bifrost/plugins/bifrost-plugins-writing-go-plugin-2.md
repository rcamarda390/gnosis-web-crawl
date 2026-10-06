---
title: "Writing Go Plugins: Step 2: Implement the Plugin Interface (cont. 1)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Writing Go Plugins: Step 2: Implement the Plugin Interface (cont. 1)."
relates_to: ["bifrost-plugins-writing-go-plugin", "bifrost-plugins-writing-go-plugin-3"]
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Writing Go Plugins: Step 2: Implement the Plugin Interface (cont. 1).

## Step 2: Implement the Plugin Interface (cont. 1)

<Tabs>
  <Tab title="v1.5.x+">
    ```go theme={null}
    package main

    import (
    	"fmt"

    	"github.com/maximhq/bifrost/core/schemas"
    )

    // Init is called when the plugin is loaded
    // config contains the plugin configuration from config.json
    func Init(config any) error {
    	fmt.Println("Init called")
    	// Initialize your plugin here (database connections, API clients, etc.)
    	return nil
    }

    // GetName returns the plugin's unique identifier
    func GetName() string {
    	return "Hello World Plugin"
    }

    // HTTPTransportPreHook intercepts requests BEFORE they enter Bifrost core
    // Modify req in-place. Return (*HTTPResponse, nil) to short-circuit.
    // Only called when using HTTP transport (bifrost-http)
    func HTTPTransportPreHook(ctx *schemas.BifrostContext, req *schemas.HTTPRequest) (*schemas.HTTPResponse, error) {
    	// Use ctx.Log for structured, scoped logging (recommended)
    	ctx.Log(schemas.LogLevelInfo, "HTTPTransportPreHook called")

    	// Read headers using case-insensitive helper (recommended)
    	contentType := req.CaseInsensitiveHeaderLookup("Content-Type")
    	fmt.Printf("Content-Type: %s\n", contentType)

    	// Modify request in-place
    	req.Headers["x-custom-header"] = "custom-value"

    	// Store values in context for use in other hooks
    	ctx.SetValue(schemas.BifrostContextKey("my-plugin-key"), "pre-hook-value")

    	// Return nil to continue, or return &schemas.HTTPResponse{} to short-circuit
    	return nil, nil
    }

    // HTTPTransportPostHook intercepts responses AFTER they exit Bifrost core
    // Modify resp in-place. Called in reverse order of pre-hooks.
    // Only called for NON-STREAMING responses when using HTTP transport (bifrost-http)
    func HTTPTransportPostHook(ctx *schemas.BifrostContext, req *schemas.HTTPRequest, resp *schemas.HTTPResponse) error {
    	ctx.Log(schemas.LogLevelInfo, "HTTPTransportPostHook called")

    	// Modify response headers
    	resp.Headers["x-processed-by"] = "my-plugin"

    	// Read context values set in pre-hook
    	if val := ctx.Value(schemas.BifrostContextKey("my-plugin-key")); val != nil {
    		fmt.Printf("Context value: %v\n", val)
    	}

    	// Return nil to continue, or return error to short-circuit
    	return nil
    }

    // HTTPTransportStreamChunkHook intercepts streaming chunks BEFORE they're sent to the client
    // Modify chunk or return nil to skip. Called in reverse order of pre-hooks.
    // Only called for STREAMING responses when using HTTP transport (bifrost-http)
    func HTTPTransportStreamChunkHook(ctx *schemas.BifrostContext, req *schemas.HTTPRequest, chunk *schemas.BifrostStreamChunk) (*schemas.BifrostStreamChunk, error) {
    	ctx.Log(schemas.LogLevelInfo, "HTTPTransportStreamChunkHook called")

    	// chunk is a typed struct containing one of:
    	// - BifrostTextCompletionResponse (text completion streaming)
    	// - BifrostChatResponse (chat completion streaming)
    	// - BifrostResponsesStreamResponse (responses API streaming)
    	// - BifrostSpeechStreamResponse (speech synthesis streaming)
    	// - BifrostTranscriptionStreamResponse (transcription streaming)
    	// - BifrostImageGenerationStreamResponse (image generation streaming)
    	// - BifrostError (error during streaming)

    	// Return chunk unchanged to pass through
    	return chunk, nil

    	// Or return nil to skip/filter this chunk:
    	// return nil, nil

    	// Or return modified chunk:
    	// modifiedChunk := &schemas.BifrostStreamChunk{BifrostChatResponse: ...}
    	// return modifiedChunk, nil
    }

    // PreRequestHook is called once per top-level request (NOT per fallback attempt).
    // This is the routing phase — use it for provider/model/fallback decisions.
    // Mutations to req.Provider/req.Model/req.Fallbacks commit and propagate to every attempt.
    // Errors are non-blocking (logged + skipped).
    func PreRequestHook(ctx *schemas.BifrostContext, req *schemas.BifrostRequest) error {
    	ctx.Log(schemas.LogLevelInfo, "PreRequestHook called")
    	// Plugins that don't participate in routing should just return nil
    	return nil
    }

    // PreLLMHook is called before the request is sent to the provider
    // This is where you can modify requests or short-circuit the flow
    func PreLLMHook(ctx *schemas.BifrostContext, req *schemas.BifrostRequest) (*schemas.BifrostRequest, *schemas.LLMPluginShortCircuit, error) {
    	ctx.Log(schemas.LogLevelInfo, "PreLLMHook called")
    	// Modify the request or return a short-circuit to skip provider call
    	return req, nil, nil
    }

    // PostLLMHook is called after receiving a response from the provider
    // This is where you can modify responses or handle errors
    func PostLLMHook(ctx *schemas.BifrostContext, resp *schemas.BifrostResponse, bifrostErr *schemas.BifrostError) (*schemas.BifrostResponse, *schemas.BifrostError, error) {
    	ctx.Log(schemas.LogLevelInfo, "PostLLMHook called")
    	// Modify the response or error before returning to caller
    	return resp, bifrostErr, nil
    }

    // Cleanup is called when Bifrost shuts down
    func Cleanup() error {
    	fmt.Println("Cleanup called")
    	// Clean up resources (close connections, flush buffers, etc.)
    	return nil
    }
    ```
