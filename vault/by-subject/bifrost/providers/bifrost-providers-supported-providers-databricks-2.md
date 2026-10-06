---
title: "Databricks: Setup & Configuration"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/databricks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Databricks: Setup & Configuration."
relates_to: ["bifrost-providers-supported-providers-databricks", "bifrost-providers-supported-providers-databricks-3"]
---

# Databricks

> Source: https://docs.getbifrost.ai/providers/supported-providers/databricks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Databricks: Setup & Configuration.

## Setup & Configuration

<Tabs>
  <Tab title="Web UI">
    1. Navigate to **Models** > **Model Providers**. Look for **Databricks** under **Configured Providers**. If it is missing, click **Add New Provider** and select **Databricks**.
    2. Click **Add Key** or edit an existing key.
    3. Set a name for your key.
    4. Enter your **Workspace URL** directly or as an environment variable (for example, `env.DATABRICKS_WORKSPACE_URL`). A scheme and trailing slash are fine.
    5. Choose an **Inference Surface**. Leave it on **Auto** unless you want to pin one surface — see [Choosing a surface](#choosing-a-surface).
    6. Pick an **Authentication Method**:
       * **Personal Access Token** - paste the token or use `env.DATABRICKS_TOKEN`.
       * **OAuth M2M (Service Principal)** - enter the client ID and secret. Leave the token blank.
    7. Optionally enable **Forward Governance Tags** to attribute usage on the Databricks side.
    8. Set **Allowed Models** to **All Models** (default) or a specific allowlist.
    9. Save the provider configuration.
  </Tab>

  <Tab title="config.json (personal access token)">
    ```json theme={null}
    {
      "providers": {
        "databricks": {
          "keys": [
            {
              "name": "databricks-key-1",
              "value": "env.DATABRICKS_TOKEN",
              "models": ["*"],
              "weight": 1.0,
              "databricks_key_config": {
                "workspace_url": "env.DATABRICKS_WORKSPACE_URL",
                "api_format": "auto"
              }
            }
          ]
        }
      }
    }
    ```
  </Tab>

## Setup & Configuration (cont. 1)

  <Tab title="config.json (OAuth M2M)">
    ```json theme={null}
    {
      "providers": {
        "databricks": {
          "keys": [
            {
              "name": "databricks-service-principal",
              "models": ["*"],
              "weight": 1.0,
              "databricks_key_config": {
                "workspace_url": "env.DATABRICKS_WORKSPACE_URL",
                "api_format": "auto",
                "client_id": "env.DATABRICKS_CLIENT_ID",
                "client_secret": "env.DATABRICKS_CLIENT_SECRET",
                "forward_gateway_tags": true
              }
            }
          ]
        }
      }
    }
    ```

    Leave the key's `value` unset on the OAuth path. Bifrost mints a token from `https://<workspace>/oidc/v1/token` with a `client_credentials` grant, caches it, and refreshes it before expiry — one token per credential set, not one per request.
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    schemas.Key{
        Value:  *schemas.NewSecretVar("env.DATABRICKS_TOKEN"),
        Models: []string{"*"},
        Weight: 1.0,
        DatabricksKeyConfig: &schemas.DatabricksKeyConfig{
            WorkspaceURL: *schemas.NewSecretVar("env.DATABRICKS_WORKSPACE_URL"),
            APIFormat:    schemas.DatabricksAPIFormatAuto,
        },
    }
    ```
  </Tab>
</Tabs>

## Key configuration reference

| Field | Required | Description |
| - | - | - |
| `workspace_url` | ✅ | Databricks workspace URL. A scheme and trailing path are tolerated. |
| `api_format` | | `auto` (default), `model_serving`, or `ai_gateway`. See below. |
| `client_id` | | OAuth M2M service principal client ID. Set with `client_secret`. |
| `client_secret` | | OAuth M2M service principal secret. Set with `client_id`. |
| `forward_gateway_tags` | | Forward Bifrost governance labels as Databricks request tags. Default `false`. |

A key needs either a `value` (personal access token) or both `client_id` and `client_secret`. Setting only one half of the service principal pair is rejected at configuration time.
