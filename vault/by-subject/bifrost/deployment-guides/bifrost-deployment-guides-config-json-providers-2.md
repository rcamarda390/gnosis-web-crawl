---
title: "Provider Setup: Common Provider Fields (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Setup: Common Provider Fields (cont. 1)."
relates_to: ["bifrost-deployment-guides-config-json-providers", "bifrost-deployment-guides-config-json-providers-3"]
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Setup: Common Provider Fields (cont. 1).

## Common Provider Fields (cont. 1)

| Field | Type | Description |
| - | - | - |
| `prompt_cache.auto_inject` | boolean | Mark the first cacheable block when the caller sent no cache markers. Off by default |
| `prompt_cache.ttl` | string | Lifetime for injected markers. Only `"1h"` is accepted; omit for the provider default |
| `prompt_cache.cache_control_injection_points` | array | Target specific messages by `role` and/or `index`. Replaces the first-block strategy when set |

***

<Tabs>
  <Tab title="OpenAI">
    ### OpenAI

    Supports multiple keys with weighted load balancing. Mark one key with `use_for_batch_api: true` to designate it for the Batch API.

    ```json theme={null}
    {
      "providers": {
        "openai": {
          "keys": [
            {
              "name": "openai-primary",
              "value": "env.OPENAI_KEY_1",
              "models": ["*"],
              "weight": 2.0
            },
            {
              "name": "openai-secondary",
              "value": "env.OPENAI_KEY_2",
              "models": ["gpt-4o-mini"],
              "weight": 1.0
            },
            {
              "name": "openai-batch",
              "value": "env.OPENAI_KEY_BATCH",
              "models": ["*"],
              "weight": 1.0,
              "use_for_batch_api": true
            }
          ],
          "network_config": {
            "default_request_timeout_in_seconds": 120,
            "max_retries": 3,
            "retry_backoff_initial": 500,
            "retry_backoff_max": 5000
          }
        }
      }
    }
    ```
  </Tab>

  <Tab title="Anthropic">
    ### Anthropic

## Common Provider Fields (cont. 2)

    ```json theme={null}
    {
      "providers": {
        "anthropic": {
          "keys": [
            {
              "name": "anthropic-primary",
              "value": "env.ANTHROPIC_KEY_1",
              "models": ["*"],
              "weight": 1.0
            },
            {
              "name": "anthropic-secondary",
              "value": "env.ANTHROPIC_KEY_2",
              "models": ["*"],
              "weight": 1.0
            }
          ],
          "network_config": {
            "default_request_timeout_in_seconds": 180
          }
        }
      }
    }
    ```

    **Override Anthropic beta headers** (optional):

    ```json theme={null}
    {
      "providers": {
        "anthropic": {
          "keys": [
            {
              "name": "primary",
              "value": "env.ANTHROPIC_API_KEY",
              "models": ["*"],
              "weight": 1.0
            }
          ],
          "network_config": {
            "beta_header_overrides": {
              "redact-thinking-": true
            }
          }
        }
      }
    }
    ```
  </Tab>

  <Tab title="Azure OpenAI">
    ### Azure OpenAI

    Azure requires `azure_key_config` on every key with `endpoint`. Bifrost uses the Azure OpenAI v1 API — no `api_version` needed. List your Azure deployment names in `models` - Bifrost routes requests using the model name as the deployment name. If your deployment names differ from the model names you use in requests, add an `aliases` map on the key.
