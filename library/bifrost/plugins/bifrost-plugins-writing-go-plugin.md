---
title: "Writing Go Plugins"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/writing-go-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Writing Go Plugins."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-writing-go-plugin-2.md
---

# Writing Go Plugins

> Source: https://docs.getbifrost.ai/plugins/writing-go-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Writing Go Plugins.

> Step-by-step guide to creating native Go plugins for Bifrost using shared object (.so) files

## Overview

This guide walks you through creating a native Go plugin for Bifrost using our [hello-world example](https://github.com/maximhq/bifrost/tree/main/examples/plugins/hello-world) as a reference. You'll learn how to structure your plugin, implement required functions, build the shared object, and integrate it with Bifrost.

## Prerequisites

Before you start, ensure you have:

* Go 1.27.4 installed (must match Bifrost's Go version)
* Linux or macOS (Go plugins are not supported on Windows)
* Bifrost installed and configured
* Basic understanding of Go programming

> [!NOTE]
>
> Make sure your go.mod has the go version pinned to 1.27.4

## Project Structure

A minimal plugin project should have the following structure:

```
hello-world/
├── main.go          # Plugin implementation
├── go.mod           # Go module definition
├── go.sum           # Dependency checksums
├── Makefile         # Build automation
└── .gitignore       # Git ignore patterns
```

## Step 1: Initialize Your Plugin Project

Create a new directory and initialize a Go module:

```bash theme={null}
mkdir my-plugin
cd my-plugin
go mod init github.com/yourusername/my-plugin
```

Add Bifrost as a dependency:

```bash theme={null}
go get github.com/maximhq/bifrost/core@latest
```

Your go.mod should look like this:

```go theme={null}
module github.com/yourusername/my-plugin

go 1.27.4

require github.com/maximhq/bifrost/core v1.2.38
```

## Step 2: Implement the Plugin Interface

Create main.go with the required plugin functions. Here's the complete hello-world example:

## Step 2: Implement the Plugin Interface (cont. 1)

> [tab] v1.5.x+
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
> // HTTPTransportPreHook intercepts requests BEFORE they enter Bifrost core
> // Modify req in-place. Return (*HTTPResponse, nil) to short-circuit.
> // Only called when using HTTP transport (bifrost-http)
> func HTTPTransportPreHook(ctx *schemas.BifrostContext, req *schemas.HTTPRequest) (*schemas.HTTPResponse, error) {
> 	// Use ctx.Log for structured, scoped logging (recommended)
> 	ctx.Log(schemas.LogLevelInfo, "HTTPTransportPreHook called")
>
> 	// Read headers using case-insensitive helper (recommended)
> 	contentType := req.CaseInsensitiveHeaderLookup("Content-Type")
> 	fmt.Printf("Content-Type: %s\n", contentType)
>
> 	// Modify request in-place
> 	req.Headers["x-custom-header"] = "custom-value"
>
> 	// Store values in context for use in other hooks
> 	ctx.SetValue(schemas.BifrostContextKey("my-plugin-key"), "pre-hook-value")
>
> 	// Return nil to continue, or return &schemas.HTTPResponse{} to short-circuit
> 	return nil, nil
> }
>
> // HTTPTransportPostHook intercepts responses AFTER they exit Bifrost core
> // Modify resp in-place. Called in reverse order of pre-hooks.
> // Streaming post-processing may run after headers are committed; use
> // HTTPTransportResponseHeadersHook for headers that must reach streaming clients.
> func HTTPTransportPostHook(ctx *schemas.BifrostContext, req *schemas.HTTPRequest, resp *schemas.HTTPResponse) error {
> 	ctx.Log(schemas.LogLevelInfo, "HTTPTransportPostHook called")
>
> 	// Read context values set in pre-hook
