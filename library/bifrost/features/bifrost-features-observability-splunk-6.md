---
title: "Splunk: Excluding attributes"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/splunk.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Splunk: Excluding attributes."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-splunk.md
  - by-subject/bifrost/features/bifrost-features-observability-splunk-5.md
---

# Splunk

> Source: https://docs.getbifrost.ai/features/observability/splunk.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Splunk: Excluding attributes.

## Excluding attributes

Some attributes are large and not needed downstream. Tool definitions are a common example, and Splunk is priced on ingest volume. List the attribute names you want left out of exported events:

```json theme={null}
{
  "name": "splunk",
  "config": {
    "endpoint": "https://localhost:8088",
    "excluded_attributes": ["gen_ai.request.tools"]
  }
}
```

Names are matched exactly, as they appear in the exported event. A name that does not match any attribute is ignored, so a typo silently has no effect. Check the spelling against an event you have already received.

Unlike disable_content_logging, this is per-attribute: everything you have not named is still exported.

## Agent Gateway

A2A traces use the existing HEC connection and event and metric indexes. Each completed trace produces a flattened event. Agent fields are agent_name, a2a_operation, a2a_task_id, a2a_task_state, and conversation_id, alongside the existing trace, request, session, status, error, latency, and governance fields.

Structured bodies use input_messages and output_messages, including returned tasks, artifacts, and accumulated streaming output. Events summarize the completed operation; they do not contain the full nested stream-event timeline. disable_content_logging, virtual-key or project content suppression, and span-attribute exclusions apply before the event is built. Raw HTTP capture is not exported to Splunk.

When metrics are enabled, bifrost.a2a.client.operation.duration records one duration in seconds per operation. Dimensions include operation, the available method and upstream_transport, governance attribution, and error_type on failures. Task and session IDs are event fields rather than metric dimensions.

```spl theme={null}
index=your_event_index agent_name=*
| stats count by a2a_operation status
```

```spl theme={null}
| mstats count(_value) AS operations avg(_value) AS average_seconds
  WHERE index=your_metrics_index
    metric_name="bifrost.a2a.client.operation.duration"
  BY operation
```

See [Agent Gateway observability](https://docs.getbifrost.ai/features/agent-gateway/observability.md#export-to-observability-connectors) for operation coverage and correlation.

## Troubleshooting

### No events in the event index

* Confirm enable_events is true and events_index names an existing event index.
* Check the Bifrost logs for HEC errors (bad token, disallowed index, TLS failure).
* Widen the Splunk time picker to All time before assuming nothing arrived.

### No metrics in the metrics index

* Confirm enable_metrics is true and metrics_index names an existing metrics index (not an event index).
* Metric searches need the leading pipe and a metric_name filter: | mstats ... WHERE index=bifrost_metrics AND metric_name=* BY metric_name. Without them Splunk returns an error or no results.

### TLS / certificate errors

* For a self-signed or private-CA HEC, set ca_cert to the PEM certificate. If verification fails with a hostname mismatch (e.g. certificate is not valid for localhost), the server certificate's SAN does not cover the host you are connecting to.

## Next steps

* [Kafka connector](by-subject/bifrost/features/bifrost-features-observability-kafka.md): stream raw JSON traces to a Kafka topic
* [OTel connector](by-subject/bifrost/features/bifrost-features-observability-otel.md): OpenTelemetry export, including to Splunk Observability Cloud via an OTLP collector
* [Content logging](https://docs.getbifrost.ai/features/observability/content-logging.md): how content export is controlled across connectors
