---
title: "Built-in Observability: Configuration (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/default.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Built-in Observability: Configuration (cont. 2)."
relates_to: ["bifrost-features-observability-default", "bifrost-features-observability-default-3", "bifrost-features-observability-default-5"]
---

# Built-in Observability

> Source: https://docs.getbifrost.ai/features/observability/default.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Built-in Observability: Configuration (cont. 2).

## Configuration (cont. 2)

    ```go theme={null}
    package main

    import (
        "context"
        bifrost "github.com/maximhq/bifrost/core"
        "github.com/maximhq/bifrost/core/schemas"
        "github.com/maximhq/bifrost/framework/logstore"
        "github.com/maximhq/bifrost/framework/pricing"
        "github.com/maximhq/bifrost/plugins/logging"
    )

    func main() {
        ctx := context.Background()
        logger := schemas.NewLogger()

        // Initialize log store (SQLite)
        store, err := logstore.NewLogStore(ctx, &logstore.Config{
            Enabled: true,
            Type:    logstore.LogStoreTypeSQLite,
            Config: &logstore.SQLiteConfig{
                Path: "./logs.db",
            },
        }, logger)
        if err != nil {
            panic(err)
        }

        // Initialize pricing manager (required for cost calculation)
        pricingManager := pricing.NewPricingManager(logger)

        // Initialize logging plugin
        loggingPlugin, err := logging.Init(ctx, logger, store, pricingManager)
        if err != nil {
            panic(err)
        }

        // Initialize Bifrost with logging plugin
        client, err := bifrost.Init(ctx, schemas.BifrostConfig{
            Account: &yourAccount,
            LLMPlugins: []schemas.LLMPlugin{loggingPlugin},
        })
        if err != nil {
            panic(err)
        }
        defer client.Shutdown()

        // All requests are now logged automatically
    }
    ```
  </Tab>
</Tabs>

***

## Accessing & Filtering Logs

Retrieve and analyze logs with powerful filtering capabilities via the UI, API, and WebSockets.

<img src="https://mintlify.s3.us-west-1.amazonaws.com/bifrost/media/ui-log-filtering.gif" alt="Advanced Log Filtering Interface" />

## Web UI

When running the Gateway, access the built-in dashboard at `http://localhost:8080`. The UI provides:

* Real-time log streaming
* Advanced filtering and search
* Detailed request/response inspection
* Token and cost analytics

## API Endpoints

Query logs programmatically using the `GET` request.

```bash theme={null}
curl 'http://localhost:8080/api/logs?' \
'providers=openai,anthropic&' \
'models=gpt-4o-mini&' \
'status=success,error&' \
'start_time=2024-01-15T00:00:00Z&' \
'end_time=2024-01-15T23:59:59Z&' \
'min_latency=1000&' \
'max_latency=5000&' \
'min_tokens=10&' \
'max_tokens=1000&' \
'min_cost=0.001&' \
'max_cost=10&' \
'content_search=python&' \
'limit=100&' \
'offset=0'
```

**Available Filters:**

| Filter | Description | Example |
| - | - | - |
| `providers` | Filter by AI providers | `openai,anthropic` |
| `models` | Filter by specific models | `gpt-4o-mini,claude-3-sonnet` |
| `status` | Request status | `success,error,processing` |
| `objects` | Request types | `chat.completion,embedding` |
| `start_time` / `end_time` | Time range (RFC3339) | `2024-01-15T10:00:00Z` |
| `min_latency` / `max_latency` | Response time (ms) | `1000` to `5000` |
| `min_tokens` / `max_tokens` | Token usage range | `10` to `1000` |
| `min_cost` / `max_cost` | Cost range (USD) | `0.001` to `10` |
| `content_search` | Search in messages | `"error handling"` |
| `tool_call_names` | Requests whose response called any of these functions | `get_weather,search` |
| `request_id` | Exact lookup on a log ID | `018f2c3d-4e5f-4a6b-8c9d-0e1f2a3b4c5d` |
| `limit` / `offset` | Pagination | `100`, `200` |

<Note>
  A log's ID **is** its request ID, so `request_id` is an exact primary-key lookup rather than a text
  search. It takes precedence over the time range — `start_time`, `end_time`, and `period` are ignored
  when it is set, so a request is found wherever it falls. `roots_only` is ignored too, so an ID naming
  a fallback child returns that child rather than collapsing it into its root. In the dashboard, pasting
  a request ID into the logs search box switches to this lookup automatically; prefix it with `id:` for
  request IDs that aren't UUIDs (any string supplied via the `x-request-id` header).
</Note>
