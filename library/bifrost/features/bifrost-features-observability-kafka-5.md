---
title: "Kafka: Agent Gateway"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/kafka.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Kafka: Agent Gateway."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-kafka.md
  - by-subject/bifrost/features/bifrost-features-observability-kafka-4.md
---

# Kafka

> Source: https://docs.getbifrost.ai/features/observability/kafka.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Kafka: Agent Gateway.

## Agent Gateway

A2A traces are published to the configured Kafka topic using the existing producer, compression, and authentication settings. The message keeps the trace payload format, with a2a.operation spans in the top-level Spans array and ordered streaming updates in each span's Events.

Operation attributes include bifrost.a2a.operation.name, gen_ai.agent.name, available task and conversation IDs, task state, transport, and governance attribution. Push operations also carry their available configuration, delivery, and attempt IDs. Trace and session identifiers retain their existing trace-level representation.

Structured request and response bodies use gen_ai.input.messages and gen_ai.output.messages, including task and artifact content and accumulated streaming output. disable_content_logging, virtual-key or project content suppression, and excluded_attributes apply before serialization. Raw HTTP capture is not included in Kafka messages, even when it is stored locally by Agent Gateway.

Consume the configured topic and select traces containing a2a.operation spans to process A2A traffic alongside LLM and MCP traces. No separate A2A topic or connector is required.

See [Agent Gateway observability](https://docs.getbifrost.ai/features/agent-gateway/observability.md#export-to-observability-connectors) for operation coverage and correlation.

## Troubleshooting

### Topic does not exist at startup

Symptom: Plugin fails to initialize with kafka plugin: topic "X" does not exist.

Fix: Either create the topic manually before starting Bifrost, or set auto_create_topic: true to have the connector create it automatically on startup (requires broker admin permissions).

### SASL authentication failure

Symptom: kafka plugin: failed to connect/authenticate with broker.

Checks:

* Confirm sasl_enabled is true and sasl credentials are set.
* Verify environment variables resolve to non-empty strings.
* For PLAIN, confirm TLS is also enabled — some brokers reject PLAIN without TLS.

### Broker unreachable

Symptom: kafka plugin: failed to connect/authenticate with broker: dial tcp ...

Checks:

* Verify the broker address is reachable from the Bifrost host: nc -zv <broker-host> <port>
* If using TLS, confirm tls_enabled is true and the CA certificate matches the broker's cert.

### Messages not appearing in topic

Symptom: Plugin initializes but no messages arrive in the topic.

Checks:

* Messages are written asynchronously — check Bifrost logs for kafka plugin: failed to write trace ... errors.
* Confirm the plugin entry has "enabled": true.
* Messages may be buffered for up to flush_interval_ms milliseconds (default 1000ms) before being flushed.

## Next steps

* [OpenTelemetry](by-subject/bifrost/features/bifrost-features-observability-otel.md) - Send traces to Grafana, Datadog, New Relic, and other OTLP backends
* [Prometheus](by-subject/bifrost/features/bifrost-features-observability-prometheus.md) - Expose metrics for scraping or push to a Prometheus stack
* [Built-in observability](by-subject/bifrost/features/bifrost-features-observability-default.md) - Query logs directly from the Bifrost dashboard
