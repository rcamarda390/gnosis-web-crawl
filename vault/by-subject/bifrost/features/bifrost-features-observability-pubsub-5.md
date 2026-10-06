---
title: "Pub/Sub: Troubleshooting"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/pubsub.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Pub/Sub: Troubleshooting."
relates_to: ["bifrost-features-observability-pubsub", "bifrost-features-observability-pubsub-4"]
---

# Pub/Sub

> Source: https://docs.getbifrost.ai/features/observability/pubsub.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Pub/Sub: Troubleshooting.

## Troubleshooting

### Topic does not exist at startup

**Symptom:** Plugin fails to initialize with an error that the topic was not found.

**Fix:** Either create the topic manually before starting Bifrost, or set `auto_create_topic: true` to have the connector create it automatically on startup (requires the `pubsub.topics.create` permission).

### Permission denied on publish

**Symptom:** `pubsub plugin: failed to publish trace ...` with a `PermissionDenied` error in the Bifrost logs.

**Checks:**

* Confirm the identity (ADC or service account) has the `pubsub.topics.publish` permission on the topic, i.e. the `roles/pubsub.publisher` role.
* If `auto_create_topic` is enabled, the identity also needs `pubsub.topics.create`.

### Authentication / credentials failure

**Symptom:** Plugin fails to initialize while creating the Pub/Sub client.

**Checks:**

* When using a service account key, verify the `env.PUBSUB_SERVICE_ACCOUNT_KEY` variable resolves to the full, valid JSON key.
* When using ADC, confirm the runtime environment actually provides credentials (Workload Identity binding, attached service account, or `GOOGLE_APPLICATION_CREDENTIALS`).
* Verify `project_id` matches the project that owns the topic.

### Messages not appearing in the subscription

**Symptom:** Plugin initializes but no messages arrive.

**Checks:**

* Publishing is asynchronous — check Bifrost logs for `pubsub plugin: failed to publish trace ...` errors.
* Confirm the plugin entry has `"enabled": true`.
* Confirm your subscription is attached to the same topic and, if it uses a filter, that the filter matches the `trace_id` attribute.

***

## Next steps

* **[Kafka](./kafka)** - Stream the same trace payloads to a Kafka topic
* **[BigQuery](./bigquery)** - Write traces directly to a BigQuery table
* **[OpenTelemetry](./otel)** - Send traces to Grafana, Datadog, New Relic, and other OTLP backends
* **[Built-in observability](./default)** - Query logs directly from the Bifrost dashboard

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
