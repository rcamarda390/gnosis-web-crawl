---
title: "Kafka"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/kafka.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Kafka."
relates_to: ["bifrost-features-observability-kafka-2"]
---

# Kafka

> Source: https://docs.getbifrost.ai/features/observability/kafka.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Kafka.

> Stream Bifrost request traces as JSON to a Kafka topic for custom analytics, archival, and downstream processing

<Note>
  The Kafka connector is an **Enterprise** feature. It requires a Bifrost Enterprise license.
</Note>

## Overview

The **Kafka connector** publishes completed Bifrost request traces as JSON messages to a configured Kafka topic. Each message is keyed by the trace ID, so all spans for a trace land on the same partition and arrive in order.

Use the Kafka connector when you want to:

* **Stream traces** into your own data platform (ClickHouse, BigQuery, Spark, etc.)
* **Archive LLM request logs** to cold storage via Kafka consumers
* **Build custom dashboards** on top of raw trace data without the built-in log store
* **Fan out** to multiple downstream systems through Kafka consumer groups

***

## How it works

After each request completes, the connector serializes the full trace — including all spans, attributes, and optionally request headers — to JSON and writes it to Kafka as a single message. The message key is the trace ID. Writes are asynchronous so they have zero impact on request latency. Messages are batched internally and flushed based on `batch_size` and `flush_interval_ms`.

***

## Setup

<Tabs group="config-method">
  <Tab title="Web UI">
    1. Navigate to **Observability** in the sidebar.
    2. Select **Kafka** from the connector list.
    3. Add at least one broker address (e.g. `localhost:9092`) and enter a **Topic** name.
    4. Configure optional settings: compression, TLS, SASL, and batch tuning.
    5. Toggle **Enabled** on, then click **Save Kafka Configuration**.

    Use the **Configure Plugin Tracing** button in the top-right to control which plugin spans are included in published trace payloads. See [Filtering plugin spans](#filtering-plugin-spans).
  </Tab>

  <Tab title="config.json">
    Minimal configuration:

    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "kafka",
          "config": {
            "brokers": ["localhost:9092"],
            "topic": "bifrost-traces"
          }
        }
      ]
    }
    ```

    Full example with TLS, SASL, and content filtering:

    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "kafka",
          "config": {
            "brokers": ["kafka.internal:9093"],
            "topic": "bifrost-traces",
            "tls_enabled": true,
            "ca_cert": "env.KAFKA_CA_CERT",
            "sasl_enabled": true,
            "sasl": {
              "mechanism": "SCRAM-SHA-256",
              "username": "env.KAFKA_USERNAME",
              "password": "env.KAFKA_PASSWORD"
            },
            "compression": "zstd",
            "batch_size": 100,
            "flush_interval_ms": 1000,
            "auto_create_topic": false,
            "disable_content_logging": false,
            "request_headers": ["x-tenant-id", "x-request-source"]
          }
        }
      ]
    }
    ```
  </Tab>
</Tabs>

***
