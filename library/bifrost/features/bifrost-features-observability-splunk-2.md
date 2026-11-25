---
title: "Splunk: Setup"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/splunk.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Splunk: Setup."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-splunk.md
  - by-subject/bifrost/features/bifrost-features-observability-splunk-3.md
---

# Splunk

> Source: https://docs.getbifrost.ai/features/observability/splunk.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Splunk: Setup.

## Setup

> [tab] Web UI
>
> 1. Navigate to Observability in the sidebar.
> 2. Select Splunk from the connector list.
> 3. Enter the HEC Endpoint (e.g. https://localhost:8088, without the /services/collector path) and the HEC Token.
> 4. Set the Event Index and, with metrics enabled, the Metrics Index.
> 5. Configure optional settings: source, sourcetype, host, TLS (CA certificate or skip-verify), request headers, and custom fields.
> 6. Toggle Enabled on, then click Save Splunk Configuration.
>
> Splunk connector configuration in the Bifrost Observability page

> [tab] config.json
>
> Minimal configuration:
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "splunk",
>       "config": {
>         "endpoint": "https://localhost:8088",
>         "token": "env.SPLUNK_HEC_TOKEN",
>         "events_index": "bifrost_llm",
>         "metrics_index": "bifrost_metrics"
>       }
>     }
>   ]
> }
> ```
>
> Full configuration:
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "splunk",
>       "config": {
>         "endpoint": "https://splunk.internal:8088",
>         "token": "env.SPLUNK_HEC_TOKEN",
>         "events_index": "bifrost_llm",
>         "metrics_index": "bifrost_metrics",
>         "source": "bifrost",
>         "sourcetype": "bifrost:llm",
>         "enable_events": true,
>         "enable_metrics": true,
>         "disable_content_logging": true,
>         "ca_cert": "env.SPLUNK_CA_CERT",
>         "request_headers": ["x-tenant-id", "x-request-source"],
>         "custom_fields": {
>           "environment": "production",
>           "region": "us-east-1"
>         }
>       }
>     }
>   ]
> }
> ```
>
> Set the referenced environment variables:
>
> ```bash theme={null}
> export SPLUNK_HEC_TOKEN="your-hec-token"
> export SPLUNK_CA_CERT="$(cat /path/to/splunk-ca.pem)"
> ```

## Configuration reference

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| endpoint | string | ✅ | - | HEC base URL, e.g. https://localhost:8088. Do not include the /services/collector path. |
| token | string \| SecretVar | ✅ | - | HEC token, sent as Authorization: Splunk <token>. Supports env.VAR_NAME. |
| events_index | string | Events only | - | Splunk event index for per-request events. Required when enable_events is true. |
| metrics_index | string | Metrics only | - | Splunk metrics index for derived metrics. Required when enable_metrics is true. |
| source | string | ❌ | bifrost | HEC source field on every event and metric. |
| sourcetype | string | ❌ | bifrost:llm | HEC sourcetype for events (metrics use bifrost:metric). Drives field extraction, so keep it stable. |
| host | string | ❌ | server hostname | HEC host field. |
| enable_events | boolean | ❌ | true | Emit one flattened event per request to the event index. |
| enable_metrics | boolean | ❌ | true | Derive and emit the metric set to the metrics index. |
| disable_content_logging | boolean | ❌ | false | Strip request/response content from events. See Controlling exported content. |
| excluded_attributes | string[] | ❌ | — | Span attribute names to leave out of exported events. See Excluding attributes. |
| ca_cert | string \| SecretVar | ❌ | - | PEM-encoded CA certificate to verify the HEC server's TLS cert. Omit to use the system CA pool. Supports env.VAR_NAME. See TLS. |
| insecure_skip_verify | boolean | ❌ | false | Disable TLS certificate verification. Development or isolated environments only; production should trust the endpoint via ca_cert instead. See TLS. |
| custom_fields | object | ❌ | - | Static key/value fields added to every event and metric. |
