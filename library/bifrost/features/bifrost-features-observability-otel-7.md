---
title: "OpenTelemetry (OTel): Popular Platform Integrations (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use OpenTelemetry (OTel): Popular Platform Integrations (cont. 2)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-otel.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-6.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-8.md
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use OpenTelemetry (OTel): Popular Platform Integrations (cont. 2).

## Popular Platform Integrations (cont. 2)

> [tab] Langfuse
>
> [Langfuse](https://langfuse.com) is an open-source LLM observability platform that accepts OpenTelemetry traces via its OTLP endpoint.
>
> > [tab] UI
> >
> > Configure the OTel plugin with the following settings:
> >
> > | Field | Value |
> > | - | - |
> > | Collector URL | https://cloud.langfuse.com/api/public/otel/v1/traces (EU) or https://us.cloud.langfuse.com/api/public/otel/v1/traces (US) |
> > | Trace Type | genai_extension |
> > | Protocol | http (required - Langfuse does not support gRPC) |
> > | Headers | Authorization: env.LANGFUSE_AUTH |
>
> > [tab] config.json
> >
> > ```json theme={null}
> > {
> >   "plugins": [
> >     {
> >       "enabled": true,
> >       "name": "otel",
> >       "config": {
> >         "service_name": "bifrost",
> >         "collector_url": "https://cloud.langfuse.com/api/public/otel",
> >         "trace_type": "genai_extension",
> >         "protocol": "http",
> >         "headers": {
> >           "Authorization": "env.LANGFUSE_AUTH"
> >         }
> >       }
> >     }
> >   ]
> > }
> > ```
> >
> > For US region, use https://us.cloud.langfuse.com/api/public/otel instead.
>
> Set up the environment variable with your Langfuse API keys:
>
> ```bash theme={null}
> # Generate base64 auth string from your Langfuse API keys
> export LANGFUSE_AUTH="Basic $(echo -n 'pk-lf-xxx:sk-lf-xxx' | base64)"
> ```
>
> Replace pk-lf-xxx and sk-lf-xxx with your Langfuse public and secret keys from your project settings.
>
> > [!NOTE]
> >
> > Langfuse only supports HTTP protocol. Do not use gRPC.
>
> See the [Langfuse OpenTelemetry documentation](https://langfuse.com/integrations/native/opentelemetry) for more details.

## Popular Platform Integrations (cont. 3)

> [tab] Databricks
>
> Databricks' [Zerobus Ingest OTLP endpoint](https://docs.databricks.com/gcp/en/ingestion/opentelemetry/) writes OpenTelemetry data directly into Unity Catalog Delta tables. Each signal targets its own table (traces → the spans table, metrics → the metrics table), passed via the x-databricks-zerobus-table-name header in catalog.schema.table format. Because the header value differs per signal, put it in trace_headers / metrics_headers and keep the shared Authorization bearer token in headers.
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "otel",
>       "config": {
>         "service_name": "bifrost",
>         "collector_url": "https://<workspace-id>.zerobus.<region>.cloud.databricks.com/v1/traces",
>         "trace_type": "genai_extension",
>         "protocol": "http",
>         "headers": {
>           "Authorization": "env.DATABRICKS_TOKEN"
>         },
>         "trace_headers": {
>           "x-databricks-zerobus-table-name": "my_catalog.my_schema.my_prefix_otel_spans"
>         },
>         "metrics_enabled": true,
>         "metrics_endpoint": "https://<workspace-id>.zerobus.<region>.cloud.databricks.com/v1/metrics",
>         "metrics_headers": {
>           "x-databricks-zerobus-table-name": "my_catalog.my_schema.my_prefix_otel_metrics"
>         }
>       }
>     }
>   ]
> }
> ```
>
> Set environment variable:
>
> ```bash theme={null}
> export DATABRICKS_TOKEN="Bearer <your-oauth-token>"
> ```
>
> > [!NOTE]
> >
