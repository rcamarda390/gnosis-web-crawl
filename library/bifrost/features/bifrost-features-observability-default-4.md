---
title: "Built-in Observability: Configuration"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/default.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Built-in Observability: Configuration."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-default.md
  - by-subject/bifrost/features/bifrost-features-observability-default-3.md
  - by-subject/bifrost/features/bifrost-features-observability-default-5.md
---

# Built-in Observability

> Source: https://docs.getbifrost.ai/features/observability/default.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Built-in Observability: Configuration.

## Configuration

Configure request tracing to control what gets logged and where it's stored.

> [tab] Using Web UI
>
> Tracing Configuration Interface
>
> 1. Navigate to [http://localhost:8080](http://localhost:8080)
> 2. Go to "Settings"
> 3. Toggle "Enable Logs"

> [tab] Using API
>
> Enable/Disable Tracing:
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/api/config' \
> --header 'Content-Type: application/json' \
> --method PUT \
> --data '{
>     "client_config": {
>         "enable_logging": true,
>         "disable_content_logging": false,
>         "drop_excess_requests": false,
>         "initial_pool_size": 300,
>          "enforce_auth_on_inference": false,
>         "prometheus_labels": [],
>         "allowed_origins": []
>     }
> }'
> ```
>
> Check Current Configuration:
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/api/config'
> ```
>
> Response includes tracing status:
>
> ```json theme={null}
> {
>     "client_config": {
>         "enable_logging": true,
>         "disable_content_logging": false,
>         "drop_excess_requests": false
>     },
>     "is_db_connected": true,
>     "is_cache_connected": true,
>     "is_logs_connected": true
> }
> ```

> [tab] Using config.json
>
> In your config.json file, you can enable logging and configure the log store:
>
> ```json theme={null}
> {
>     "client": {
>         "enable_logging": true,
>         "disable_content_logging": false,
>         "drop_excess_requests": false,
>         "initial_pool_size": 300
>     },
>     "logs_store": {
>         "enabled": true,
>         "type": "sqlite",
>         "config": {
>             "path": "./logs.db"
>         }
>     }
> }
> ```
>
> * enable_logging: Master toggle for request tracing.
> * disable_content_logging: Disable logging of request/response content, but still log usage metadata (latency, cost, token count, etc.).
> * logs_store: Check Log Store Options for more details.

## Configuration (cont. 1)

> [tab] Using Go SDK
>
> When using Bifrost as a Go SDK, initialize the logging plugin manually:
>
> ```go theme={null}
> package main
>
> import (
>     "context"
>     bifrost "github.com/maximhq/bifrost/core"
>     "github.com/maximhq/bifrost/core/schemas"
>     "github.com/maximhq/bifrost/framework/logstore"
>     "github.com/maximhq/bifrost/framework/pricing"
>     "github.com/maximhq/bifrost/plugins/logging"
> )
>
> func main() {
>     ctx := context.Background()
>     logger := schemas.NewLogger()
>
>     // Initialize log store (SQLite)
>     store, err := logstore.NewLogStore(ctx, &logstore.Config{
>         Enabled: true,
>         Type:    logstore.LogStoreTypeSQLite,
>         Config: &logstore.SQLiteConfig{
>             Path: "./logs.db",
>         },
>     }, logger)
>     if err != nil {
>         panic(err)
>     }
>
>     // Initialize pricing manager (required for cost calculation)
>     pricingManager := pricing.NewPricingManager(logger)
>
>     // Initialize logging plugin
>     loggingPlugin, err := logging.Init(ctx, logger, store, pricingManager)
>     if err != nil {
>         panic(err)
>     }
>
>     // Initialize Bifrost with logging plugin
>     client, err := bifrost.Init(ctx, schemas.BifrostConfig{
>         Account: &yourAccount,
>         LLMPlugins: []schemas.LLMPlugin{loggingPlugin},
>     })
>     if err != nil {
>         panic(err)
>     }
>     defer client.Shutdown()
>
>     // All requests are now logged automatically
> }
> ```

## Accessing & Filtering Logs

Retrieve and analyze logs with powerful filtering capabilities via the UI, API, and WebSockets.

Advanced Log Filtering Interface
