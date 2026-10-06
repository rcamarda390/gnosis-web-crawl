---
title: "Splunk: Troubleshooting"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/splunk.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Splunk: Troubleshooting."
relates_to: ["bifrost-features-observability-splunk", "bifrost-features-observability-splunk-5"]
---

# Splunk

> Source: https://docs.getbifrost.ai/features/observability/splunk.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Splunk: Troubleshooting.

## Troubleshooting

### No events in the event index

* Confirm `enable_events` is true and `events_index` names an existing **event** index.
* Check the Bifrost logs for HEC errors (bad token, disallowed index, TLS failure).
* Widen the Splunk time picker to **All time** before assuming nothing arrived.

### No metrics in the metrics index

* Confirm `enable_metrics` is true and `metrics_index` names an existing **metrics** index (not an event index).
* Metric searches need the leading pipe and a `metric_name` filter: `| mstats ... WHERE index=bifrost_metrics AND metric_name=* BY metric_name`. Without them Splunk returns an error or no results.

### TLS / certificate errors

* For a self-signed or private-CA HEC, set `ca_cert` to the PEM certificate. If verification fails with a hostname mismatch (e.g. `certificate is not valid for localhost`), the server certificate's SAN does not cover the host you are connecting to.

***

## Next steps

* **[Kafka connector](/features/observability/kafka)**: stream raw JSON traces to a Kafka topic
* **[OTel connector](/features/observability/otel)**: OpenTelemetry export, including to Splunk Observability Cloud via an OTLP collector
* **[Content logging](/features/observability/content-logging)**: how content export is controlled across connectors

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
