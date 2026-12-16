---
title: "Custom Providers: 3. Feature Testing and Rollouts"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-providers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Custom Providers: 3. Feature Testing and Rollouts."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-custom-providers.md
  - by-subject/bifrost/providers/bifrost-providers-custom-providers-8.md
---

# Custom Providers

> Source: https://docs.getbifrost.ai/providers/custom-providers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Custom Providers: 3. Feature Testing and Rollouts.

## 3. Feature Testing and Rollouts

Test new features with limited user groups:

```json theme={null}
{
    "openai-beta-streaming": {
        "keys": [{ "name": "openai-streaming-key-1", "value": "env.PROVIDER_API_KEY", "models": ["*"], "weight": 1.0 }],
        "custom_provider_config": {
            "base_provider_type": "openai",
            "allowed_requests": {
                "chat_completion": true,
                "chat_completion_stream": true,
                "embedding": false
            }
        }
    },
    "openai-stable": {
        "keys": [{ "name": "openai-stable-key-1", "value": "env.PROVIDER_API_KEY", "models": ["*"], "weight": 1.0 }],
        "custom_provider_config": {
            "base_provider_type": "openai",
            "allowed_requests": {
                "chat_completion": true,
                "chat_completion_stream": false,
                "embedding": true
            }
        }
    }
}
```

## Making Requests

Use your custom provider name in requests:

```bash theme={null}
# Request to custom provider
curl --location 'http://localhost:8080/v1/chat/completions' \
--header 'Content-Type: application/json' \
--data '{
    "model": "openai-custom/gpt-4o-mini",
    "messages": [
        {"role": "user", "content": "Hello!"}
    ]
}'
```

## Relationship to Provider Configuration

Custom providers extend the standard provider configuration system. They inherit all the capabilities of their base provider while adding request type restrictions.

Learn more about provider configuration:

* [Gateway Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md)
* [Go SDK Provider Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-provider-configuration.md)

## Next Steps

* [Fallbacks](by-subject/bifrost/features/bifrost-features-fallbacks.md) - Automatic failover between providers
* [Load Balancing](by-subject/bifrost/features/bifrost-features-keys-management.md) - Intelligent API key management with weighted load balancing
* [Governance](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) - Advanced access control and monitoring
