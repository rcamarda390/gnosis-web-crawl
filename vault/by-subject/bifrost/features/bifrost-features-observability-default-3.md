---
title: "Built-in Observability: How It Works"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/default.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Built-in Observability: How It Works."
relates_to: ["bifrost-features-observability-default", "bifrost-features-observability-default-2", "bifrost-features-observability-default-4"]
---

# Built-in Observability

> Source: https://docs.getbifrost.ai/features/observability/default.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Built-in Observability: How It Works.

## How It Works

The logging plugin intercepts all requests flowing through Bifrost using the plugin architecture, ensuring your LLM requests maintain optimal performance:

1. **PreLLMHook**: Captures request metadata (provider, model, input messages, parameters).
2. **Async Processing**: Logs are written in background goroutines with `sync.Pool` optimization.
3. **PostLLMHook**: Updates log entry with response data (output, tokens, cost, latency, errors).
4. **Real-time Updates**: WebSocket broadcasts keep the UI synchronized.

All logging operations are non-blocking, ensuring your LLM requests maintain optimal performance.

***

## Configuration

Configure request tracing to control what gets logged and where it's stored.

<Tabs group="tracing-config">
  <Tab title="Using Web UI">
    <img src="https://mintcdn.com/bifrost/haPSvjWru9cl-Jd-/media/ui-tracing-config.png?fit=max&auto=format&n=haPSvjWru9cl-Jd-&q=85&s=8be893a785c1d3720c791b75e0f1160a" alt="Tracing Configuration Interface" width="3492" height="2358" data-path="media/ui-tracing-config.png" />

    1. Navigate to **[http://localhost:8080](http://localhost:8080)**
    2. Go to **"Settings"**
    3. Toggle **"Enable Logs"**
  </Tab>

  <Tab title="Using API">
    **Enable/Disable Tracing:**

    ```bash theme={null}
    curl --location 'http://localhost:8080/api/config' \
    --header 'Content-Type: application/json' \
    --method PUT \
    --data '{
        "client_config": {
            "enable_logging": true,
            "disable_content_logging": false,
            "drop_excess_requests": false,
            "initial_pool_size": 300,
             "enforce_auth_on_inference": false,
            "prometheus_labels": [],
            "allowed_origins": []
        }
    }'
    ```

    **Check Current Configuration:**

    ```bash theme={null}
    curl --location 'http://localhost:8080/api/config'
    ```

    **Response includes tracing status:**

    ```json theme={null}
    {
        "client_config": {
            "enable_logging": true,
            "disable_content_logging": false,
            "drop_excess_requests": false
        },
        "is_db_connected": true,
        "is_cache_connected": true,
        "is_logs_connected": true
    }
    ```
  </Tab>

  <Tab title="Using config.json">
    In your `config.json` file, you can enable logging and configure the log store:

## Configuration (cont. 1)

    ```json theme={null}
    {
        "client": {
            "enable_logging": true,
            "disable_content_logging": false,
            "drop_excess_requests": false,
            "initial_pool_size": 300
        },
        "logs_store": {
            "enabled": true,
            "type": "sqlite",
            "config": {
                "path": "./logs.db"
            }
        }
    }
    ```

    * **`enable_logging`**: Master toggle for request tracing.
    * **`disable_content_logging`**: Disable logging of request/response content, but still log usage metadata (latency, cost, token count, etc.).
    * **`logs_store`**: Check [Log Store Options](#log-store-options) for more details.
  </Tab>

  <Tab title="Using Go SDK">
    When using Bifrost as a Go SDK, initialize the logging plugin manually:
