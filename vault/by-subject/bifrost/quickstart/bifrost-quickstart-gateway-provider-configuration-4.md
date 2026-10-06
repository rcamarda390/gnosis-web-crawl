---
title: "Provider Configuration: Custom Base URL"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Configuration: Custom Base URL."
relates_to: ["bifrost-quickstart-gateway-provider-configuration", "bifrost-quickstart-gateway-provider-configuration-3", "bifrost-quickstart-gateway-provider-configuration-5"]
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Configuration: Custom Base URL.

## Custom Base URL

Override the default API endpoint for a provider. This is useful for connecting to self-hosted models, local development servers, or OpenAI-compatible APIs like vLLM, Ollama, or LiteLLM.

<Tabs group="base-url-config">
  <Tab title="Using Web UI">
    <Frame>
      <video autoPlay playsInline muted>
        <source src="https://mintcdn.com/bifrost/QhwzFTmnYXQflIop/media/custom-base-url.mp4?fit=max&auto=format&n=QhwzFTmnYXQflIop&q=85&s=dc5f4842c4e6ec2a423731f1eda5e201" type="video/mp4" data-path="media/custom-base-url.mp4" />
      </video>
    </Frame>

    1. Navigate to **"Model Providers"** → **"Configurations"** → **"OpenAI"** → **"Provider level configuration"** → **"Network config"**
    2. Set **Base URL**: `http://localhost:8000`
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
        "network_config": {
            "base_url": "http://localhost:8000"
        }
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
          "network_config": {
            "base_url": "http://localhost:8000"
          }
        }
      }
    }
    ```
  </Tab>
</Tabs>

<Note>
  For self-hosted providers like Ollama and SGL, `base_url` is required. For
  standard providers, it's optional and overrides the default endpoint.
</Note>

## Private Network Access

If your provider runs on a private IP address (e.g. a local vLLM or Ollama instance on `192.168.x.x` or `10.x.x.x`), set `allow_private_network: true` in `network_config`. Link-local addresses (`169.254.x.x`) remain blocked regardless of this setting.

<Tabs group="private-network">
  <Tab title="Using API">
    ```bash theme={null}
    curl --location 'http://localhost:8080/api/providers' \
    --header 'Content-Type: application/json' \
    --data '{
        "provider": "ollama-local",
        "keys": [
            {
                "name": "ollama-key",
                "value": "dummy",
                "models": ["*"],
                "weight": 1.0
            }
        ],
        "network_config": {
            "base_url": "http://192.168.1.195:8000",
            "allow_private_network": true
        }
    }'
    ```
  </Tab>

  <Tab title="Using config.json">
    ```json theme={null}
    {
      "providers": {
        "ollama-local": {
          "keys": [
            {
              "name": "ollama-key",
              "value": "dummy",
              "models": ["*"],
              "weight": 1.0
            }
          ],
          "network_config": {
            "base_url": "http://192.168.1.195:8000",
            "allow_private_network": true
          }
        }
      }
    }
    ```
  </Tab>
</Tabs>
