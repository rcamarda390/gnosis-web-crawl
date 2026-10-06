---
title: "Splunk: Setup"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/splunk.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Splunk: Setup."
relates_to: ["bifrost-features-observability-splunk", "bifrost-features-observability-splunk-3"]
---

# Splunk

> Source: https://docs.getbifrost.ai/features/observability/splunk.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Splunk: Setup.

## Setup

<Tabs group="config-method">
  <Tab title="Web UI">
    1. Navigate to **Observability** in the sidebar.
    2. Select **Splunk** from the connector list.
    3. Enter the **HEC Endpoint** (e.g. `https://localhost:8088`, without the `/services/collector` path) and the **HEC Token**.
    4. Set the **Event Index** and, with metrics enabled, the **Metrics Index**.
    5. Configure optional settings: source, sourcetype, host, TLS (CA certificate or skip-verify), request headers, and custom fields.
    6. Toggle **Enabled** on, then click **Save Splunk Configuration**.

    <Frame>
      <img src="https://mintcdn.com/bifrost/BVvl3c9DeClSoUDy/media/ui-observability-splunk.png?fit=max&auto=format&n=BVvl3c9DeClSoUDy&q=85&s=af931825e1ed033e1fbe52a5ff6fe687" alt="Splunk connector configuration in the Bifrost Observability page" width="2086" height="1780" data-path="media/ui-observability-splunk.png" />
    </Frame>
  </Tab>

  <Tab title="config.json">
    Minimal configuration:

    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "splunk",
          "config": {
            "endpoint": "https://localhost:8088",
            "token": "env.SPLUNK_HEC_TOKEN",
            "events_index": "bifrost_llm",
            "metrics_index": "bifrost_metrics"
          }
        }
      ]
    }
    ```

    Full configuration:

## Setup (cont. 1)

    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "splunk",
          "config": {
            "endpoint": "https://splunk.internal:8088",
            "token": "env.SPLUNK_HEC_TOKEN",
            "events_index": "bifrost_llm",
            "metrics_index": "bifrost_metrics",
            "source": "bifrost",
            "sourcetype": "bifrost:llm",
            "enable_events": true,
            "enable_metrics": true,
            "disable_content_logging": true,
            "ca_cert": "env.SPLUNK_CA_CERT",
            "request_headers": ["x-tenant-id", "x-request-source"],
            "custom_fields": {
              "environment": "production",
              "region": "us-east-1"
            }
          }
        }
      ]
    }
    ```

    Set the referenced environment variables:

    ```bash theme={null}
    export SPLUNK_HEC_TOKEN="your-hec-token"
    export SPLUNK_CA_CERT="$(cat /path/to/splunk-ca.pem)"
    ```
  </Tab>
</Tabs>

***
