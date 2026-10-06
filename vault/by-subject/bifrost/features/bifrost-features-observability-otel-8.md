---
title: "OpenTelemetry (OTel): Popular Platform Integrations (cont. 3)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenTelemetry (OTel): Popular Platform Integrations (cont. 3)."
relates_to: ["bifrost-features-observability-otel", "bifrost-features-observability-otel-7", "bifrost-features-observability-otel-9"]
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenTelemetry (OTel): Popular Platform Integrations (cont. 3).

## Popular Platform Integrations (cont. 3)

    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "otel",
          "config": {
            "service_name": "bifrost",
            "collector_url": "https://<workspace-id>.zerobus.<region>.cloud.databricks.com/v1/traces",
            "trace_type": "genai_extension",
            "protocol": "http",
            "headers": {
              "Authorization": "env.DATABRICKS_TOKEN"
            },
            "trace_headers": {
              "x-databricks-zerobus-table-name": "my_catalog.my_schema.my_prefix_otel_spans"
            },
            "metrics_enabled": true,
            "metrics_endpoint": "https://<workspace-id>.zerobus.<region>.cloud.databricks.com/v1/metrics",
            "metrics_headers": {
              "x-databricks-zerobus-table-name": "my_catalog.my_schema.my_prefix_otel_metrics"
            }
          }
        }
      ]
    }
    ```

    Set environment variable:

    ```bash theme={null}
    export DATABRICKS_TOKEN="Bearer <your-oauth-token>"
    ```

    <Note>
      The token is an OAuth bearer token minted from a Databricks service principal, and static tokens expire after one hour. For long-running deployments, front Bifrost with an [OpenTelemetry Collector using `oauth2clientauthextension`](https://learn.microsoft.com/en-us/azure/databricks/ingestion/opentelemetry/configure) to refresh the token automatically, and point `collector_url` / `metrics_endpoint` at that Collector instead. See the [Databricks OTLP setup guide](https://learn.microsoft.com/en-us/azure/databricks/ingestion/opentelemetry/configure) for creating the target tables and granting the service principal access.
    </Note>
  </Tab>

  <Tab title="Self-Hosted">
    Use the included Docker Compose stack or point to your own collector:

## Popular Platform Integrations (cont. 4)

    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "otel",
          "config": {
            "service_name": "bifrost",
            "collector_url": "http://your-collector:4318",
            "trace_type": "genai_extension",
            "protocol": "http"
          }
        }
      ]
    }
    ```
  </Tab>
</Tabs>

***

## Captured Data

Each trace includes comprehensive LLM operation metadata following OpenTelemetry semantic conventions:

## Span Attributes

* **Span Name**: Based on request type (`gen_ai.chat`, `gen_ai.text`, `gen_ai.embedding`, etc.)
* **Service Info**: `service.name=bifrost`, `service.version`
* **Provider & Model**: `gen_ai.provider.name`, `gen_ai.request.model`
* **Session**: `session.id` on the root span when the request carries an `x-bf-session-id` header (see [Session Tracking](#session-tracking))

## Request Parameters

* Temperature, max\_tokens, top\_p, stop sequences
* Presence/frequency penalties
* Tool configurations and parallel tool calls
* Custom parameters via `ExtraParams`

## Input/Output Data

* Complete chat history with role-based messages
* Prompt text for completions
* Response content with role attribution
* Tool calls and results

When Enterprise guardrail redaction is enabled, Bifrost applies trace redaction replacements before exporting completed traces to OTel. Exported span content receives the redacted or placeholderized value, but reversible reveal mappings are not exported. For the full mode matrix, see [Guardrail Redaction](/enterprise/guardrails/redaction).
