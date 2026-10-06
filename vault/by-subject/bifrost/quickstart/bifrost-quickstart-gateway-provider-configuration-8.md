---
title: "Provider Configuration: Setting Up a Proxy"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Configuration: Setting Up a Proxy."
relates_to: ["bifrost-quickstart-gateway-provider-configuration", "bifrost-quickstart-gateway-provider-configuration-7", "bifrost-quickstart-gateway-provider-configuration-9"]
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Configuration: Setting Up a Proxy.

## Setting Up a Proxy

Route requests through proxies for compliance, security, or geographic requirements. This example shows both HTTP proxy for OpenAI and authenticated SOCKS5 proxy for Anthropic, useful for corporate environments or regional access.

<Tabs group="proxy-config">
  <Tab title="Using Web UI">
    <img src="https://mintcdn.com/bifrost/haPSvjWru9cl-Jd-/media/ui-proxy-setup.png?fit=max&auto=format&n=haPSvjWru9cl-Jd-&q=85&s=de55ac1effe8b49c4ac60079f987e5ed" alt="Proxy Configuration Interface" width="3492" height="2358" data-path="media/ui-proxy-setup.png" />

    1. Navigate to **"Model Providers"** → **"Configurations"** → **{Provider}** → **"Provider level configuration"** → **"Proxy config"**
    2. Select **Proxy Type**: HTTP or SOCKS5
    3. Set **Proxy URL**: `http://localhost:8000`
    4. Add credentials if needed (username/password)
    5. Save configuration
  </Tab>

## Setting Up a Proxy (cont. 1)

  <Tab title="Using API">
    ```bash theme={null}
    # HTTP proxy for OpenAI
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
        "proxy_config": {
            "type": "http",
            "url": "http://localhost:8000"
        }
    }'

    # SOCKS5 proxy with authentication for Anthropic
    curl --location 'http://localhost:8080/api/providers' \
    --header 'Content-Type: application/json' \
    --data '{
        "provider": "anthropic",
        "keys": [
            {
                "name": "anthropic-key-1",
                "value": "env.ANTHROPIC_API_KEY",
                "models": ["*"],
                "weight": 1.0
            }
        ],
        "proxy_config": {
            "type": "socks5",
            "url": "http://localhost:8000",
            "username": "user",
            "password": "password"
        }
    }'
    ```
  </Tab>

## Setting Up a Proxy (cont. 2)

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
          "proxy_config": {
            "type": "http",
            "url": "http://localhost:8000"
          }
        },
        "anthropic": {
          "keys": [
            {
              "name": "anthropic-key-1",
              "value": "env.ANTHROPIC_API_KEY",
              "models": ["*"],
              "weight": 1.0
            }
          ],
          "proxy_config": {
            "type": "socks5",
            "url": "http://localhost:8000",
            "username": "user",
            "password": "password"
          }
        }
      }
    }
    ```
  </Tab>
</Tabs>
