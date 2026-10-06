---
title: "OpenTelemetry (OTel): Popular Platform Integrations (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenTelemetry (OTel): Popular Platform Integrations (cont. 1)."
relates_to: ["bifrost-features-observability-otel", "bifrost-features-observability-otel-6", "bifrost-features-observability-otel-8"]
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenTelemetry (OTel): Popular Platform Integrations (cont. 1).

## Popular Platform Integrations (cont. 1)

  <Tab title="Honeycomb">
    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "otel",
          "config": {
            "service_name": "bifrost",
            "collector_url": "https://api.honeycomb.io",
            "trace_type": "genai_extension",
            "protocol": "http",
            "headers": {
              "x-honeycomb-team": "env.HONEYCOMB_API_KEY",
              "x-honeycomb-dataset": "bifrost-traces"
            }
          }
        }
      ]
    }
    ```

    Set environment variable:

    ```bash theme={null}
    export HONEYCOMB_API_KEY="your-api-key"
    ```
  </Tab>

  <Tab title="Langfuse">
    [Langfuse](https://langfuse.com) is an open-source LLM observability platform that accepts OpenTelemetry traces via its OTLP endpoint.

    <Tabs>
      <Tab title="UI">
        Configure the OTel plugin with the following settings:

        | Field | Value |
        | - | - |
        | **Collector URL** | `https://cloud.langfuse.com/api/public/otel/v1/traces` (EU) or `https://us.cloud.langfuse.com/api/public/otel/v1/traces` (US) |
        | **Trace Type** | `genai_extension` |
        | **Protocol** | `http` (required - Langfuse does not support gRPC) |
        | **Headers** | `Authorization`: `env.LANGFUSE_AUTH` |
      </Tab>

      <Tab title="config.json">
        ```json theme={null}
        {
          "plugins": [
            {
              "enabled": true,
              "name": "otel",
              "config": {
                "service_name": "bifrost",
                "collector_url": "https://cloud.langfuse.com/api/public/otel",
                "trace_type": "genai_extension",
                "protocol": "http",
                "headers": {
                  "Authorization": "env.LANGFUSE_AUTH"
                }
              }
            }
          ]
        }
        ```

        For US region, use `https://us.cloud.langfuse.com/api/public/otel` instead.
      </Tab>
    </Tabs>

## Popular Platform Integrations (cont. 2)

    Set up the environment variable with your Langfuse API keys:

    ```bash theme={null}
    # Generate base64 auth string from your Langfuse API keys
    export LANGFUSE_AUTH="Basic $(echo -n 'pk-lf-xxx:sk-lf-xxx' | base64)"
    ```

    Replace `pk-lf-xxx` and `sk-lf-xxx` with your Langfuse public and secret keys from your project settings.

    <Note>
      Langfuse only supports HTTP protocol. Do not use gRPC.
    </Note>

    See the [Langfuse OpenTelemetry documentation](https://langfuse.com/integrations/native/opentelemetry) for more details.
  </Tab>

  <Tab title="Databricks">
    Databricks' [Zerobus Ingest OTLP endpoint](https://docs.databricks.com/gcp/en/ingestion/opentelemetry/) writes OpenTelemetry data directly into Unity Catalog Delta tables. Each signal targets its **own** table (traces → the spans table, metrics → the metrics table), passed via the `x-databricks-zerobus-table-name` header in `catalog.schema.table` format. Because the header value differs per signal, put it in [`trace_headers` / `metrics_headers`](#per-signal-headers) and keep the shared `Authorization` bearer token in `headers`.
