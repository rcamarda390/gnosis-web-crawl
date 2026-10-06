---
title: "Maxim AI"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/maxim.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Maxim AI."
relates_to: ["bifrost-features-observability-maxim-2"]
---

# Maxim AI

> Source: https://docs.getbifrost.ai/features/observability/maxim.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Maxim AI.

> Integrate Maxim SDK for comprehensive LLM observability, tracing, and evaluation.

## Overview

Bifrost provides comprehensive LLM observability through the **Maxim plugin**, enabling seamless tracking, evaluation, and analysis of AI interactions. The plugin automatically forwards all LLM requests and responses to Maxim's platform for detailed monitoring and performance insights.

![Maxim Logs](https://github.com/maximhq/bifrost/blob/main/docs/media/maxim-logs.png?raw=true)

***

## Setup

The Maxim plugin enables seamless observability and evaluation of LLM interactions by forwarding inputs/outputs to Maxim's platform:

<Tabs group="setup-method">
  <Tab title="Go SDK">
    ```go theme={null}
    package main

    import (
        "context"
        bifrost "github.com/maximhq/bifrost/core"
        "github.com/maximhq/bifrost/core/schemas"
        maxim "github.com/maximhq/bifrost/plugins/maxim"
    )

    func main() {
        // Initialize Maxim plugin
        maximPlugin, err := maxim.Init(maxim.Config{
            ApiKey:    "your_maxim_api_key",
            LogRepoId: "your_default_repo_id", // Optional: fallback repository
        })
        if err != nil {
            panic(err)
        }

        // Initialize Bifrost with the plugin
        client, err := bifrost.Init(context.Background(), schemas.BifrostConfig{
            Account: &yourAccount,
            LLMPlugins: []schemas.LLMPlugin{maximPlugin},
        })
        if err != nil {
            panic(err)
        }
        defer client.Shutdown()

        // All requests will now be traced to Maxim
    }
    ```
  </Tab>

  <Tab title="config.json">
    For HTTP transport, configure via environment variables:

    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "maxim",
          "config": {
            "api_key": "your_maxim_api_key",
            "log_repo_id": "your_default_repo_id"
          }
        }
      ]
    }
    ```
  </Tab>
</Tabs>

## Configuration

| Field | Type | Required | Description |
| - | - | - | - |
| `ApiKey` | `string` | ✅ Yes | Your Maxim API key for authentication |
| `LogRepoId` | `string` | ❌ No | Default log repository ID (can be overridden per request) |

## Repository Selection

The plugin uses repository selection with the following priority:

1. **Header/Context Repository** - Highest priority
2. **Default Repository** (from plugin config) - Fallback
3. **Skip Logging** - If neither is available

<Tabs group="repository-selection">
  <Tab title="Go SDK">
    ```go theme={null}
    ctx := context.Background()

    // Use specific repository for this request
    ctx = context.WithValue(ctx, maxim.LogRepoIDKey, "project-specific-repo")
    ```
  </Tab>

  <Tab title="Gateway">
    ```bash theme={null}
    # Use default repository (from config)
    curl -X POST http://localhost:8080/v1/chat/completions \
      -d '{"model": "gpt-4", "messages": [...]}'

    # Override with specific repository
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "x-bf-maxim-log-repo-id: project-specific-repo" \
      -d '{"model": "gpt-4", "messages": [...]}'
    ```
  </Tab>
</Tabs>
