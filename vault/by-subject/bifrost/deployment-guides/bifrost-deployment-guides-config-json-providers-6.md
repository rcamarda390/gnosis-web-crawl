---
title: "Provider Setup: Common Provider Fields (cont. 9)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Setup: Common Provider Fields (cont. 9)."
relates_to: ["bifrost-deployment-guides-config-json-providers", "bifrost-deployment-guides-config-json-providers-5", "bifrost-deployment-guides-config-json-providers-7"]
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Setup: Common Provider Fields (cont. 9).

## Common Provider Fields (cont. 9)

        ```json theme={null}
        {
          "providers": {
            "vertex": {
              "keys": [
                {
                  "name": "vertex-workload-identity",
                  "value": "",
                  "models": ["*"],
                  "weight": 1.0,
                  "vertex_key_config": {
                    "project_id": "my-gcp-project",
                    "region": "us-central1"
                  }
                }
              ]
            }
          }
        }
        ```
      </Tab>
    </Tabs>
  </Tab>

  <Tab title="Databricks">
    ### Databricks

    Databricks keys carry a workspace URL and, optionally, an OAuth machine-to-machine service principal. Both Databricks inference surfaces are served by this one provider; `api_format` selects between them, and `auto` picks by model name.

    <Tabs>
      <Tab title="Personal Access Token">
        ```json theme={null}
        {
          "providers": {
            "databricks": {
              "keys": [
                {
                  "name": "databricks-main",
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

      <Tab title="OAuth M2M (Service Principal)">
        Leave `value` unset. Bifrost mints and refreshes tokens from the workspace OIDC endpoint.

## Common Provider Fields (cont. 10)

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
                    "api_format": "model_serving",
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
      </Tab>
    </Tabs>

    See [Databricks](/providers/supported-providers/databricks) for the full field reference.
  </Tab>

  <Tab title="Groq / Gemini / Mistral / Others">
    ### Standard API-Key Providers

    These providers follow the same simple pattern - one or more keys with weights. Replace the provider name and env var name accordingly.
