---
title: "BigQuery: Configuration"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/bigquery.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use BigQuery: Configuration."
relates_to: ["bifrost-features-observability-bigquery", "bifrost-features-observability-bigquery-3"]
---

# BigQuery

> Source: https://docs.getbifrost.ai/features/observability/bigquery.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use BigQuery: Configuration.

## Configuration

<Tabs group="config-method">
  <Tab title="Web UI">
    1. Open the **Observability** page in the Bifrost dashboard.
    2. Select the **BigQuery** connector.
    3. Fill in the configuration fields:
       * **GCP Project ID** — the project that contains your dataset (required).
       * **Dataset ID** and **Table ID** — defaults are `bifrost_traces` and `traces`.
       * **Location** — the dataset region (e.g. `US`, `EU`, `us-central1`).
       * **Authentication Mode** — **Application Default Credentials** (recommended) or **Service Account Key**.
       * **Disable Content Logging**, **Auto-Create Table**, **Request Headers**, **Flush Interval**, **Buffer Size**, and **Custom Labels** as needed.
    4. Toggle **Enabled** on and click **Save BigQuery Configuration**.

           <img src="https://mintcdn.com/bifrost/UB7XLg5xLpl3w36W/media/ui-bigquery-config.png?fit=max&auto=format&n=UB7XLg5xLpl3w36W&q=85&s=0f5e7168fc5468ab01d30bbf46fb98de" alt="BigQuery connector configuration in the Observability page" width="2086" height="1812" data-path="media/ui-bigquery-config.png" />

    <Tip>
      If you turn **Auto-Create Table** off, the form exposes a **View table schema** dialog with a ready-to-run `CREATE TABLE` statement (including partitioning and clustering) that you can copy and run in BigQuery yourself. See [Table Schema](#table-schema) below.
    </Tip>
  </Tab>

  <Tab title="config.json">
    ### Minimal (ADC)

    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "bigquery",
          "config": {
            "project_id": "my-gcp-project"
          }
        }
      ]
    }
    ```

    ### Full configuration

## Configuration (cont. 1)

    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "bigquery",
          "config": {
            "project_id": "my-gcp-project",
            "dataset_id": "bifrost_traces",
            "table_id": "traces",
            "location": "US",
            "service_account_key": "env.GCP_SERVICE_ACCOUNT_KEY",
            "create_table_if_not_exists": true,
            "flush_interval_seconds": 5,
            "buffer_size": 500,
            "disable_content_logging": false,
            "request_headers": ["X-Tenant-ID", "x-custom-*"],
            "custom_labels": {
              "environment": "production",
              "region": "env.DEPLOY_REGION"
            }
          }
        }
      ]
    }
    ```

    When using a service account key, set the environment variable to the unescaped JSON:

    ```bash theme={null}
    export GCP_SERVICE_ACCOUNT_KEY='{"type":"service_account","project_id":"...", ...}'
    ```

    ### Field reference
