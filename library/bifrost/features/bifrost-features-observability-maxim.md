---
title: "Maxim AI"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/maxim.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Maxim AI."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-maxim-2.md
---

# Maxim AI

> Source: https://docs.getbifrost.ai/features/observability/maxim.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Maxim AI.

> Integrate Maxim SDK for comprehensive LLM observability, tracing, and evaluation.

## Overview

Bifrost provides comprehensive LLM observability through the Maxim plugin, enabling seamless tracking, evaluation, and analysis of AI interactions. The plugin automatically forwards all LLM requests and responses to Maxim's platform for detailed monitoring and performance insights.

Maxim Logs

## Setup

The Maxim plugin enables seamless observability and evaluation of LLM interactions by forwarding inputs/outputs to Maxim's platform:

> [tab] Go SDK
>
> ```go theme={null}
> package main
>
> import (
>     "context"
>     bifrost "github.com/maximhq/bifrost/core"
>     "github.com/maximhq/bifrost/core/schemas"
>     maxim "github.com/maximhq/bifrost/plugins/maxim"
> )
>
> func main() {
>     // Initialize Maxim plugin
>     maximPlugin, err := maxim.Init(maxim.Config{
>         ApiKey:    "your_maxim_api_key",
>         LogRepoId: "your_default_repo_id", // Optional: fallback repository
>     })
>     if err != nil {
>         panic(err)
>     }
>
>     // Initialize Bifrost with the plugin
>     client, err := bifrost.Init(context.Background(), schemas.BifrostConfig{
>         Account: &yourAccount,
>         LLMPlugins: []schemas.LLMPlugin{maximPlugin},
>     })
>     if err != nil {
>         panic(err)
>     }
>     defer client.Shutdown()
>
>     // All requests will now be traced to Maxim
> }
> ```

> [tab] config.json
>
> For HTTP transport, configure via environment variables:
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "maxim",
>       "config": {
>         "api_key": "your_maxim_api_key",
>         "log_repo_id": "your_default_repo_id"
>       }
>     }
>   ]
> }
> ```

## Configuration

| Field | Type | Required | Description |
| - | - | - | - |
| ApiKey | string | ✅ Yes | Your Maxim API key for authentication |
| LogRepoId | string | ❌ No | Default log repository ID (can be overridden per request) |

## Repository Selection

The plugin uses repository selection with the following priority:

1. Header/Context Repository - Highest priority
2. Default Repository (from plugin config) - Fallback
3. Skip Logging - If neither is available

> [tab] Go SDK
>
> ```go theme={null}
> ctx := context.Background()
>
> // Use specific repository for this request
> ctx = context.WithValue(ctx, maxim.LogRepoIDKey, "project-specific-repo")
> ```

> [tab] Gateway
>
> ```bash theme={null}
> # Use default repository (from config)
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -d '{"model": "gpt-4", "messages": [...]}'
>
> # Override with specific repository
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "x-bf-maxim-log-repo-id: project-specific-repo" \
>   -d '{"model": "gpt-4", "messages": [...]}'
> ```

## Trace Propagation

The plugin supports custom session, trace, and generation IDs for advanced tracing scenarios:

> [tab] Go SDK
>
> ```go theme={null}
> ctx := context.Background()
>
> // Prefer typed keys from the Maxim plugin
> ctx = context.WithValue(ctx, maxim.TraceIDKey, "custom-trace-123")
> ctx = context.WithValue(ctx, maxim.GenerationIDKey, "custom-gen-456")
> ctx = context.WithValue(ctx, maxim.SessionIDKey, "user-session-789")
>
> // Optionally set human-friendly names
> ctx = context.WithValue(ctx, maxim.TraceNameKey, "checkout-flow")
> ctx = context.WithValue(ctx, maxim.GenerationNameKey, "rerank-step")
> ```

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "x-bf-maxim-trace-id: custom-trace-123" \
>   -H "x-bf-maxim-generation-id: custom-gen-456" \
>   -H "x-bf-maxim-session-id: user-session-789" \
>   -H "x-bf-maxim-trace-name: checkout-flow" \
>   -H "x-bf-maxim-generation-name: rerank-step" \
>   -d '{"model": "gpt-4", "messages": [...]}'
> ```
