---
title: "Splunk: Configuration reference (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/splunk.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Splunk: Configuration reference (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-splunk.md
  - by-subject/bifrost/features/bifrost-features-observability-splunk-2.md
  - by-subject/bifrost/features/bifrost-features-observability-splunk-4.md
---

# Splunk

> Source: https://docs.getbifrost.ai/features/observability/splunk.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Splunk: Configuration reference (cont. 1).

## Configuration reference (cont. 1)

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| request_headers | string[] | ❌ | - | Request-header name patterns to capture onto events. Use an explicit allowlist of exact header names. Wildcards (x-custom-*, *) are supported but can capture credentials such as Authorization, so use them only after reviewing every matching header. |
| batch_max_bytes | integer | ❌ | 524288 | Flush a HEC batch once its concatenated bodies reach this many bytes. |
| flush_interval_ms | integer | ❌ | 1000 | Maximum time buffered events wait before a flush. |
| post_workers | integer | ❌ | 4 | Concurrent HEC poster goroutines (capped at 64). |
| indexer_ack | boolean | ❌ | false | Enable HEC indexer acknowledgement for confirmed delivery. Set this when the HEC token has acknowledgement enabled. See Indexer acknowledgement. |
| ack_poll_interval_ms | integer | ❌ | 1000 | How often to poll Splunk for acknowledgement. Only used when indexer_ack is true. |
| ack_timeout_ms | integer | ❌ | 30000 | How long an unacknowledged batch waits before the client resends it. Only used when indexer_ack is true. |
| max_ack_attempts | integer | ❌ | 3 | Maximum POST attempts per batch before it is dropped. Only used when indexer_ack is true. |

> [!NOTE]
>
> Events and metrics are independent. Run metrics-only by setting enable_events: false (then events_index is not required), or events-only with enable_metrics: false (then metrics_index is not required). At least one of the two must be enabled.

## Searching your data

Events and metrics live in different index types, so they are queried differently.

Events: a normal search against the event index:

```
index=bifrost_llm sourcetype="bifrost:llm" status=error
```

Each event exposes flat, top-level fields: request_id, trace_id, provider, model, status, input_tokens, output_tokens, total_tokens, cost, latency_ms, and attribution fields.

Metrics: use mstats (note the leading pipe and the metric_name filter, both required):

```
| mstats avg(_value) WHERE index=bifrost_metrics AND metric_name=* BY metric_name
```

To break a single metric down by dimension:

```
| mstats avg(_value) WHERE index=bifrost_metrics AND metric_name="bifrost.requests.total" BY provider, model
```

## TLS

HEC is served over HTTPS. The connector verifies the server certificate against the system CA pool by default. For an on-prem HEC that uses a self-signed or private-CA certificate, you have two options:

* ca_cert (recommended): supply the PEM-encoded CA certificate so the self-signed/private-CA endpoint is *trusted* while verification stays on:

  ```json theme={null}
  {
    "ca_cert": "env.SPLUNK_CA_CERT"
  }
  ```

* insecure_skip_verify (development / isolated environments only): disable verification entirely. This encrypts the connection but does not authenticate it, leaving it open to man-in-the-middle attacks. Not for production, use ca_cert instead.

  ```json theme={null}
  {
    "insecure_skip_verify": true
  }
  ```

> [!WARNING]
>
> insecure_skip_verify takes precedence over ca_cert: when it is enabled, verification is off and ca_cert is ignored. Prefer ca_cert in production, and always reference it via an environment variable (env.SPLUNK_CA_CERT) rather than embedding PEM text directly in config.json or the database.
