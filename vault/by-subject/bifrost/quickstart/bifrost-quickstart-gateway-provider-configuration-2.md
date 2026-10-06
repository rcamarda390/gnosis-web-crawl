---
title: "Provider Configuration: Multi-Provider Setup (cont. 2)"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Configuration: Multi-Provider Setup (cont. 2)."
relates_to: ["bifrost-quickstart-gateway-provider-configuration", "bifrost-quickstart-gateway-provider-configuration-3"]
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Configuration: Multi-Provider Setup (cont. 2).

## Multi-Provider Setup (cont. 2)

    ```json theme={null}
    {
      "providers": {
        "openai": {
          "keys": [
            {
              "name": "openai-key",
              "value": "env.OPENAI_API_KEY",
              "models": ["*"],
              "weight": 1.0
            }
          ]
        },
        "anthropic": {
          "keys": [
            {
              "name": "anthropic-key",
              "value": "env.ANTHROPIC_API_KEY",
              "models": ["*"],
              "weight": 1.0
            }
          ]
        },
        "vllm-local": {
          "keys": [
            {
              "name": "vllm-key",
              "value": "dummy",
              "models": ["*"],
              "weight": 1.0
            }
          ],
          "network_config": {
            "base_url": "http://vllm-endpoint:8000",
            "default_request_timeout_in_seconds": 60
          },
          "custom_provider_config": {
            "base_provider_type": "openai",
            "allowed_requests": {
              "chat_completion": true,
              "chat_completion_stream": true
            }
          }
        }
      }
    }
    ```
  </Tab>
</Tabs>

<Tip>
  **Kubernetes DNS (only for custom endpoint):** When running in Kubernetes, use fully qualified domain names (FQDN) like `http://<service>.<namespace>.svc.cluster.local:8000` for cross-namespace custom endpoints. Short names like `http://<service>:8000` only work within the same namespace.
</Tip>

<Tip>
  **Air-gapped or self-signed certificates:** If your custom provider uses HTTPS
  with a self-signed or internal CA certificate, add `"insecure_skip_verify":
      true` or `"ca_cert_pem": "-----BEGIN CERTIFICATE-----\n...\n-----END
      CERTIFICATE-----"` to `network_config`. See [Custom Providers -
  TLS](../../providers/custom-providers#tls-for-self-signed-or-internal-certificates)
  for details.
</Tip>

## Making Requests

Once providers are configured, you can make requests to any specific provider. This example shows how to send a request directly to OpenAI's GPT-4o Mini model. Bifrost handles the provider-specific API formatting automatically.

```bash theme={null}
curl --location 'http://localhost:8080/v1/chat/completions' \
--header 'Content-Type: application/json' \
--data '{
    "model": "openai/gpt-4o-mini",
    "messages": [
        {"role": "user", "content": "Hello!"}
    ]
}'
```

## Environment Variables

Set up your API keys for the providers you want to use. Bifrost supports both direct key values and environment variable references with the `env.` prefix:

```bash theme={null}
export OPENAI_API_KEY="your-openai-api-key"
export ANTHROPIC_API_KEY="your-anthropic-api-key"
export MISTRAL_API_KEY="your-mistral-api-key"
export CEREBRAS_API_KEY="your-cerebras-api-key"
export DEEPSEEK_API_KEY="your-deepseek-api-key"
export GROQ_API_KEY="your-groq-api-key"
export COHERE_API_KEY="your-cohere-api-key"
```

**Environment Variable Handling:**

* Use `"value": "env.VARIABLE_NAME"` to reference environment variables
* Use `"value": "sk-proj-xxxxxxxxx"` to pass keys directly
* All sensitive data is automatically redacted in GET requests and UI responses for security
