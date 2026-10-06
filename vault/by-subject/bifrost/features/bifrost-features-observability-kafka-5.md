---
title: "Kafka: Troubleshooting"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/kafka.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Kafka: Troubleshooting."
relates_to: ["bifrost-features-observability-kafka", "bifrost-features-observability-kafka-4"]
---

# Kafka

> Source: https://docs.getbifrost.ai/features/observability/kafka.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Kafka: Troubleshooting.

## Troubleshooting

### Topic does not exist at startup

**Symptom:** Plugin fails to initialize with `kafka plugin: topic "X" does not exist`.

**Fix:** Either create the topic manually before starting Bifrost, or set `auto_create_topic: true` to have the connector create it automatically on startup (requires broker admin permissions).

### SASL authentication failure

**Symptom:** `kafka plugin: failed to connect/authenticate with broker`.

**Checks:**

* Confirm `sasl_enabled` is `true` and `sasl` credentials are set.
* Verify environment variables resolve to non-empty strings.
* For `PLAIN`, confirm TLS is also enabled — some brokers reject PLAIN without TLS.

### Broker unreachable

**Symptom:** `kafka plugin: failed to connect/authenticate with broker: dial tcp ...`

**Checks:**

* Verify the broker address is reachable from the Bifrost host: `nc -zv <broker-host> <port>`
* If using TLS, confirm `tls_enabled` is `true` and the CA certificate matches the broker's cert.

### Messages not appearing in topic

**Symptom:** Plugin initializes but no messages arrive in the topic.

**Checks:**

* Messages are written asynchronously — check Bifrost logs for `kafka plugin: failed to write trace ...` errors.
* Confirm the plugin entry has `"enabled": true`.
* Messages may be buffered for up to `flush_interval_ms` milliseconds (default 1000ms) before being flushed.

***

## Next steps

* **[OpenTelemetry](./otel)** - Send traces to Grafana, Datadog, New Relic, and other OTLP backends
* **[Prometheus](./prometheus)** - Expose metrics for scraping or push to a Prometheus stack
* **[Built-in observability](./default)** - Query logs directly from the Bifrost dashboard

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
