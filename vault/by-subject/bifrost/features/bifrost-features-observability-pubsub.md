---
title: "Pub/Sub"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/pubsub.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Pub/Sub."
relates_to: ["bifrost-features-observability-pubsub-2"]
---

# Pub/Sub

> Source: https://docs.getbifrost.ai/features/observability/pubsub.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Pub/Sub.

> Publish Bifrost request traces as JSON to a Google Cloud Pub/Sub topic for custom analytics, archival, and downstream processing

<Note>
  The Pub/Sub connector is an **Enterprise** feature. It requires a Bifrost Enterprise license.
</Note>

## Overview

The **Pub/Sub connector** publishes completed Bifrost request traces as JSON messages to a Google Cloud Pub/Sub topic. Each message carries the full trace and is stamped with a `trace_id` attribute, so subscribers can filter and route without parsing the payload.

Use the Pub/Sub connector when you want to:

* **Stream traces** into your own data platform (BigQuery, Dataflow, ClickHouse, etc.) via Pub/Sub subscriptions
* **Archive LLM request logs** to cold storage through a push or pull subscription
* **Build custom dashboards** on top of raw trace data without the built-in log store
* **Fan out** to multiple downstream systems using independent subscriptions on the same topic

***

## How it works

After each request completes, the connector serializes the full trace — including all spans, attributes, and optionally request headers — to JSON and publishes it to the configured topic as a single message. Each message carries a `trace_id` attribute set to the trace ID. Publishing is non-blocking, so it has zero impact on request latency: the message is handed to the Pub/Sub client, which batches and sends it in the background, and publish failures are surfaced asynchronously in the Bifrost logs.

***

## Setup

<Tabs group="config-method">
  <Tab title="Web UI">
    1. Navigate to **Observability** in the sidebar.
    2. Select **Pub/Sub** from the connector list.
    3. Enter your **GCP Project ID** and **Topic ID** (the topic ID only, not the full resource name).
    4. Provide credentials: paste a **service account key** (or reference it via an environment variable), or leave it empty to use **Application Default Credentials (ADC)**.
    5. Configure optional settings: auto-create topic and content logging.
    6. Toggle **Enabled** on, then click **Save** to apply the configuration.

    Use the **Configure Plugin Tracing** button in the top-right to control which plugin spans are included in published trace payloads. See [Filtering plugin spans](#filtering-plugin-spans).
  </Tab>

  <Tab title="config.json">
    Minimal configuration (uses Application Default Credentials):

    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "pubsub",
          "config": {
            "project_id": "my-gcp-project",
            "topic_id": "bifrost-traces"
          }
        }
      ]
    }
    ```

    Full example with an explicit service account key and content filtering:

    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "pubsub",
          "config": {
            "project_id": "my-gcp-project",
            "topic_id": "bifrost-traces",
            "service_account_key": "env.PUBSUB_SERVICE_ACCOUNT_KEY",
            "auto_create_topic": false,
            "disable_content_logging": false,
            "request_headers": ["x-tenant-id", "x-request-source"],
            "plugin_span_filter": {
              "mode": "exclude",
              "plugins": ["logging", "telemetry", "compat", "pubsub"]
            }
          }
        }
      ]
    }
    ```
  </Tab>
</Tabs>

***
