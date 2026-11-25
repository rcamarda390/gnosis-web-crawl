---
title: "Pub/Sub: Agent Gateway"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/pubsub.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Pub/Sub: Agent Gateway."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-pubsub.md
  - by-subject/bifrost/features/bifrost-features-observability-pubsub-4.md
---

# Pub/Sub

> Source: https://docs.getbifrost.ai/features/observability/pubsub.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Pub/Sub: Agent Gateway.

## Agent Gateway

A2A traces are published to the configured Pub/Sub topic using the existing publisher and credentials. The message keeps the trace payload format, with a2a.operation spans in the top-level Spans array and ordered streaming updates in each span's Events.

Operation attributes include bifrost.a2a.operation.name, gen_ai.agent.name, available task and conversation IDs, task state, transport, and governance attribution. Push operations also carry their available configuration, delivery, and attempt IDs. Trace and session identifiers retain their existing trace-level representation.

Structured request and response bodies use gen_ai.input.messages and gen_ai.output.messages, including task and artifact content and accumulated streaming output. disable_content_logging, virtual-key or project content suppression, and excluded_attributes apply before serialization. Raw HTTP capture is not included in Pub/Sub messages, even when it is stored locally by Agent Gateway.

Read the configured topic through a subscription and select traces containing a2a.operation spans. No separate A2A topic or connector is required.

See [Agent Gateway observability](https://docs.getbifrost.ai/features/agent-gateway/observability.md#export-to-observability-connectors) for operation coverage and correlation.

## Troubleshooting

### Topic does not exist at startup

Symptom: Plugin fails to initialize with an error that the topic was not found.

Fix: Either create the topic manually before starting Bifrost, or set auto_create_topic: true to have the connector create it automatically on startup (requires the pubsub.topics.create permission).

### Permission denied on publish

Symptom: pubsub plugin: failed to publish trace ... with a PermissionDenied error in the Bifrost logs.

Checks:

* Confirm the identity (ADC or service account) has the pubsub.topics.publish permission on the topic, i.e. the roles/pubsub.publisher role.
* If auto_create_topic is enabled, the identity also needs pubsub.topics.create.

### Authentication / credentials failure

Symptom: Plugin fails to initialize while creating the Pub/Sub client.

Checks:

* When using a service account key, verify the env.PUBSUB_SERVICE_ACCOUNT_KEY variable resolves to the full, valid JSON key.
* When using ADC, confirm the runtime environment actually provides credentials (Workload Identity binding, attached service account, or GOOGLE_APPLICATION_CREDENTIALS).
* Verify project_id matches the project that owns the topic.

### Messages not appearing in the subscription

Symptom: Plugin initializes but no messages arrive.

Checks:

* Publishing is asynchronous — check Bifrost logs for pubsub plugin: failed to publish trace ... errors.
* Confirm the plugin entry has "enabled": true.
* Confirm your subscription is attached to the same topic and, if it uses a filter, that the filter matches the trace_id attribute.

## Next steps

* [Kafka](by-subject/bifrost/features/bifrost-features-observability-kafka.md) - Stream the same trace payloads to a Kafka topic
* [BigQuery](by-subject/bifrost/features/bifrost-features-observability-bigquery.md) - Write traces directly to a BigQuery table
* [OpenTelemetry](by-subject/bifrost/features/bifrost-features-observability-otel.md) - Send traces to Grafana, Datadog, New Relic, and other OTLP backends
* [Built-in observability](by-subject/bifrost/features/bifrost-features-observability-default.md) - Query logs directly from the Bifrost dashboard
