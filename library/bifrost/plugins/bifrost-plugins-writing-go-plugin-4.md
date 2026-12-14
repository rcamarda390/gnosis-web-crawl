---
title: "Writing Go Plugins: Step 2: Implement the Plugin Interface (cont. 6)"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing Go Plugins: Step 2: Implement the Plugin Interface (cont. 6)."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-3.md
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-5.md
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing Go Plugins: Step 2: Implement the Plugin Interface (cont. 6).

## Step 2: Implement the Plugin Interface (cont. 6)

> 	fmt.Println("PreLLMHook called")
> 	// Modify the request or return a short-circuit to skip provider call
> 	return req, nil, nil
> }
>
> // PostLLMHook is called after receiving a response from the provider
> // This is where you can modify responses or handle errors
> func PostLLMHook(ctx *schemas.BifrostContext, resp *schemas.BifrostResponse, bifrostErr *schemas.BifrostError) (*schemas.BifrostResponse, *schemas.BifrostError, error) {
> 	fmt.Println("PostLLMHook called")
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

## Step 2: Implement the Plugin Interface (cont. 7)

> [tab] v1.3.x
>
> ```go theme={null}
> package main
>
> import (
> 	"fmt"
>
> 	"github.com/maximhq/bifrost/core/schemas"
> )
>
> // Init is called when the plugin is loaded
> // config contains the plugin configuration from config.json
> func Init(config any) error {
> 	fmt.Println("Init called")
> 	// Initialize your plugin here (database connections, API clients, etc.)
> 	return nil
> }
>
> // GetName returns the plugin's unique identifier
> func GetName() string {
> 	return "Hello World Plugin"
> }
>
> // TransportInterceptor modifies raw HTTP headers and body
> // Only called when using HTTP transport (bifrost-http)
> func TransportInterceptor(ctx *schemas.BifrostContext, url string, headers map[string]string, body map[string]any) (map[string]string, map[string]any, error) {
> 	fmt.Println("TransportInterceptor called")
> 	// Modify headers or body before they enter Bifrost core
> 	return headers, body, nil
> }
>
> // PreHook is called before the request is sent to the provider
> // This is where you can modify requests or short-circuit the flow
> func PreHook(ctx *schemas.BifrostContext, req *schemas.BifrostRequest) (*schemas.BifrostRequest, *schemas.PluginShortCircuit, error) {
> 	fmt.Println("PreHook called")
> 	// Modify the request or return a short-circuit to skip provider call
> 	return req, nil, nil
> }
>
> // PostHook is called after receiving a response from the provider
> // This is where you can modify responses or handle errors
> func PostHook(ctx *schemas.BifrostContext, resp *schemas.BifrostResponse, bifrostErr *schemas.BifrostError) (*schemas.BifrostResponse, *schemas.BifrostError, error) {
> 	fmt.Println("PostHook called")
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
