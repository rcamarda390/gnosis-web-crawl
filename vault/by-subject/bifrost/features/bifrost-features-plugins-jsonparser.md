---
title: "JSON Parser"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/plugins/jsonparser.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use JSON Parser."
relates_to: ["bifrost-features-plugins-jsonparser-2"]
---

# JSON Parser

> Source: https://docs.getbifrost.ai/features/plugins/jsonparser.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use JSON Parser.

> A simple Bifrost plugin that handles partial JSON chunks in streaming responses by making them valid JSON objects.

## Overview

When using AI providers that stream JSON responses, the individual chunks often contain incomplete JSON that cannot be parsed directly. This plugin automatically detects and fixes partial JSON chunks by adding the necessary closing braces, brackets, and quotes to make them valid JSON.

## Features

* **Automatic JSON Completion**: Detects partial JSON and adds missing closing characters
* **Streaming Only**: Processes only streaming responses (non-streaming responses are ignored)
* **Flexible Usage Modes**: Supports two usage types for different deployment scenarios
* **Safe Fallback**: Returns original content if JSON cannot be fixed
* **Memory Leak Prevention**: Automatic cleanup of stale accumulated content with configurable intervals
* **Zero Dependencies**: Only depends on Go's standard library

## Usage Types

The plugin supports two usage types:

1. **AllRequests**: Processes all streaming responses automatically
2. **PerRequest**: Processes only when explicitly enabled via request context

```go theme={null}
package main

import (
    "time"
    "github.com/maximhq/bifrost/core"
    "github.com/maximhq/bifrost/core/schemas"
    "github.com/maximhq/bifrost/plugins/jsonparser"
)

func main() {
    // Create the JSON parser plugin for all requests
    jsonPlugin := jsonparser.NewJsonParserPlugin(jsonparser.PluginConfig{
        Usage:           jsonparser.AllRequests,
        CleanupInterval: 2 * time.Minute,  // Cleanup every 2 minutes
        MaxAge:          10 * time.Minute,  // Remove entries older than 10 minutes
    })

    // Initialize Bifrost with the plugin
    client, err := bifrost.Init(context.Background(), schemas.BifrostConfig{
        Account: &MyAccount{},
        LLMPlugins: []schemas.LLMPlugin{
            jsonPlugin,
        },
    })

    if err != nil {
        panic(err)
    }

    // Use the client normally - JSON parsing happens automatically
    // in the PostLLMHook for all streaming responses
}
```

## PerRequest Mode

```go theme={null}
package main

import (
    "context"
    "time"
    "github.com/maximhq/bifrost/core"
    "github.com/maximhq/bifrost/core/schemas"
    "github.com/maximhq/bifrost/plugins/jsonparser"
)

func main() {
    // Create the JSON parser plugin for per-request control
    jsonPlugin := jsonparser.NewJsonParserPlugin(jsonparser.PluginConfig{
        Usage:           jsonparser.PerRequest,
        CleanupInterval: 2 * time.Minute,  // Cleanup every 2 minutes
        MaxAge:          10 * time.Minute,  // Remove entries older than 10 minutes
    })

    // Initialize Bifrost with the plugin
    client, err := bifrost.Init(context.Background(), schemas.BifrostConfig{
        Account: &MyAccount{},
        LLMPlugins: []schemas.LLMPlugin{
            jsonPlugin,
        },
    })

    if err != nil {
        panic(err)
    }

    ctx := context.WithValue(context.Background(), jsonparser.EnableStreamingJSONParser, true)

    // Enable JSON parsing for specific requests
    stream, bifrostErr := client.ChatCompletionStreamRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), request)
    if bifrostErr != nil {
            // handle error
    }
    for chunk := range stream {
        _ = chunk // handle each streaming chunk
    }
}
```

## Configuration

```go theme={null}
// Custom cleanup configuration
plugin := jsonparser.NewJsonParserPlugin(jsonparser.PluginConfig{
    Usage:           jsonparser.AllRequests,
    CleanupInterval: 2 * time.Minute,  // Cleanup every 2 minutes
    MaxAge:          10 * time.Minute,  // Remove entries older than 10 minutes
})
```

#### Default Values

* **CleanupInterval**: 5 minutes (how often to run cleanup)
* **MaxAge**: 30 minutes (how old entries can be before cleanup)
* **Usage**: Must be specified (AllRequests or PerRequest)
