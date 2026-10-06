---
title: "Provider Configuration: Send Back Raw Response"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Configuration: Send Back Raw Response."
relates_to: ["bifrost-quickstart-gateway-provider-configuration", "bifrost-quickstart-gateway-provider-configuration-8", "bifrost-quickstart-gateway-provider-configuration-10"]
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Configuration: Send Back Raw Response.

## Send Back Raw Response

Include the original provider response alongside Bifrost's standardized response format. Useful for debugging and accessing provider-specific metadata.

<Note>
  You can override this per request using the `x-bf-send-back-raw-response`
  header (`"true"` or `"false"`), regardless of the provider-level config. See
  [Request Options](../../providers/request-options#send-back-raw-response) for
  details.
</Note>

<Tabs group="raw-response">
  <Tab title="Using Web UI">
    <img src="https://mintcdn.com/bifrost/NXcbzch8DxxqGB-u/media/ui-raw-response.png?fit=max&auto=format&n=NXcbzch8DxxqGB-u&q=85&s=ea6a5fb31847f99883b68ab33d847353" alt="Raw Response Configuration Interface" width="3492" height="2358" data-path="media/ui-raw-response.png" />

    1. Navigate to **"Model Providers"** → **"Configurations"** → **{Provider}** → **"Provider level configuration"** → **"Performance tuning"**
    2. Toggle **"Include Raw Response"** to enabled
    3. Save configuration
  </Tab>

  <Tab title="Using API">
    ```bash theme={null}
    curl --location 'http://localhost:8080/api/providers' \
    --header 'Content-Type: application/json' \
    --data '{
        "provider": "openai",
        "keys": [
            {
                "name": "openai-key-1",
                "value": "env.OPENAI_API_KEY",
                "models": ["*"],
                "weight": 1.0
            }
        ],
        "send_back_raw_response": true
    }'
    ```
  </Tab>

  <Tab title="Using config.json">
    ```json theme={null}
    {
      "providers": {
        "openai": {
          "keys": [
            {
              "name": "openai-key-1",
              "value": "env.OPENAI_API_KEY",
              "models": ["*"],
              "weight": 1.0
            }
          ],
          "send_back_raw_response": true
        }
      }
    }
    ```
  </Tab>
</Tabs>

When enabled, the raw provider response appears in `extra_fields.raw_response`:

## Send Back Raw Response (cont. 1)

```json theme={null}
{
    "choices": [...],
    "usage": {...},
    "extra_fields": {
        "provider": "openai",
        "raw_response": {
            // Original OpenAI response here
        }
    }
}
```

## Send Back Raw Request

Include the original request sent to the provider alongside Bifrost's response. Useful for debugging request transformations and verifying what was actually sent to the provider.

<Note>
  You can override this per request using the `x-bf-send-back-raw-request`
  header (`"true"` or `"false"`), regardless of the provider-level config. See
  [Request Options](../../providers/request-options#send-back-raw-request) for
  details.
</Note>

<Tabs group="raw-request">
  <Tab title="Using Web UI">
    <img src="https://mintcdn.com/bifrost/NXcbzch8DxxqGB-u/media/ui-raw-request.png?fit=max&auto=format&n=NXcbzch8DxxqGB-u&q=85&s=2f009a76cf0acd1dc237513eaffb912e" alt="Raw Request Configuration Interface" width="3492" height="2358" data-path="media/ui-raw-request.png" />

    1. Navigate to **"Model Providers"** → **"Configurations"** → **{Provider}** → **"Provider level configuration"** → **"Performance tuning"**
    2. Toggle **"Include Raw Request"** to enabled
    3. Save configuration
  </Tab>

  <Tab title="Using API">
    ```bash theme={null}
    curl --location 'http://localhost:8080/api/providers' \
    --header 'Content-Type: application/json' \
    --data '{
        "provider": "openai",
        "keys": [
            {
                "name": "openai-key-1",
                "value": "env.OPENAI_API_KEY",
                "models": ["*"],
                "weight": 1.0
            }
        ],
        "send_back_raw_request": true
    }'
    ```
  </Tab>

  <Tab title="Using config.json">
    ```json theme={null}
    {
      "providers": {
        "openai": {
          "keys": [
            {
              "name": "openai-key-1",
              "value": "env.OPENAI_API_KEY",
              "models": ["*"],
              "weight": 1.0
            }
          ],
          "send_back_raw_request": true
        }
      }
    }
    ```
  </Tab>
</Tabs>

When enabled, the raw provider request appears in `extra_fields.raw_request`:
