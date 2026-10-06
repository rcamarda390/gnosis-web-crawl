---
title: "Provider Setup: Common Provider Fields (cont. 3)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Setup: Common Provider Fields (cont. 3)."
relates_to: ["bifrost-deployment-guides-config-json-providers", "bifrost-deployment-guides-config-json-providers-2", "bifrost-deployment-guides-config-json-providers-4"]
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Setup: Common Provider Fields (cont. 3).

## Common Provider Fields (cont. 3)

    <Tabs>
      <Tab title="API Key">
        ```json theme={null}
        {
          "providers": {
            "azure": {
              "keys": [
                {
                  "name": "azure-primary",
                  "value": "env.AZURE_API_KEY",
                  "models": ["gpt-4o", "gpt-4o-mini"],
                  "weight": 1.0,
                  "azure_key_config": {
                    "endpoint": "env.AZURE_ENDPOINT"
                  }
                }
              ]
            }
          }
        }
        ```

        Set environment variables:

        ```bash theme={null}
        export AZURE_API_KEY="your-azure-api-key"
        export AZURE_ENDPOINT="https://your-resource.openai.azure.com"
        ```
      </Tab>

      <Tab title="Managed Identity / DefaultAzureCredential">
        When `value` is empty or omitted, Bifrost uses `DefaultAzureCredential` - which resolves credentials from Workload Identity, VM managed identity, or `az login`.

        ```json theme={null}
        {
          "providers": {
            "azure": {
              "keys": [
                {
                  "name": "azure-workload-identity",
                  "value": "",
                  "models": ["gpt-4o"],
                  "weight": 1.0,
                  "azure_key_config": {
                    "endpoint": "env.AZURE_ENDPOINT"
                  }
                }
              ]
            }
          }
        }
        ```
      </Tab>
    </Tabs>

    **Deployment name aliases** - when your Azure deployment names differ from the model names in requests, use `aliases`:

## Common Provider Fields (cont. 4)

    ```json theme={null}
    {
      "providers": {
        "azure": {
          "keys": [
            {
              "name": "azure-primary",
              "value": "env.AZURE_API_KEY",
              "models": ["gpt-4o"],
              "weight": 1.0,
              "aliases": {
                "gpt-4o": "gpt-4o-prod-deployment"
              },
              "azure_key_config": {
                "endpoint": "env.AZURE_ENDPOINT"
              }
            }
          ]
        }
      }
    }
    ```

    <Note>
      `aliases` values can also be objects, not just plain strings. The object form lets you tag each alias with a canonical `model_name` (improves pricing/log attribution when the wire ID is opaque), a `model_family` for routing, and per-alias provider overrides like `api_version` or `endpoint`. See [Aliasing Models](/providers/aliasing-models) for the full schema.
    </Note>

    **Multi-region failover** (two keys, different regions):

    ```json theme={null}
    {
      "providers": {
        "azure": {
          "keys": [
            {
              "name": "eastus",
              "value": "env.AZURE_KEY_EAST",
              "models": ["gpt-4o"],
              "weight": 1.0,
              "azure_key_config": {
                "endpoint": "env.AZURE_ENDPOINT_EAST"
              }
            },
            {
              "name": "westus",
              "value": "env.AZURE_KEY_WEST",
              "models": ["gpt-4o"],
              "weight": 1.0,
              "azure_key_config": {
                "endpoint": "env.AZURE_ENDPOINT_WEST"
              }
            }
          ]
        }
      }
    }
    ```
  </Tab>

  <Tab title="AWS Bedrock">
    ### AWS Bedrock

    Bedrock requires `bedrock_key_config` with at minimum a `region`. Three auth modes:
