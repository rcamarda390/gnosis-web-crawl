---
title: "Provider Configuration: Custom Headers"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Configuration: Custom Headers."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration-5.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration-7.md
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Configuration: Custom Headers.

## Custom Headers

Bifrost supports two ways to add custom headers to provider requests: static headers configured at the provider level, and dynamic headers passed per-request.

#### Static Headers (Provider Level)

Configure headers that are automatically included in every request to a specific provider. This is useful for provider-specific requirements, API versioning, or organizational metadata.

> [tab] Using Web UI
>
> Extra Headers Configuration Interface
>
> 1. Navigate to "Model Providers" → "Configurations" → "OpenAI" → "Provider level configuration" → "Network config"
> 2. Add headers in the "Extra Headers" section
> 3. Save configuration

> [tab] Using API
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/api/providers' \
> --header 'Content-Type: application/json' \
> --data '{
>     "provider": "openai",
>     "keys": [
>         {
>             "name": "openai-key-1",
>             "value": "env.OPENAI_API_KEY",
>             "models": ["*"],
>             "weight": 1.0
>         }
>     ],
>     "network_config": {
>         "extra_headers": {
>             "x-custom-org": "my-organization",
>             "x-environment": "production",
>             "x-client-secret": "env.UPSTREAM_CLIENT_SECRET"
>         }
>     }
> }'
> ```

> [tab] Using config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "openai": {
>       "keys": [
>         {
>           "name": "openai-key-1",
>           "value": "env.OPENAI_API_KEY",
>           "models": ["*"],
>           "weight": 1.0
>         }
>       ],
>       "network_config": {
>         "extra_headers": {
>           "x-custom-org": "my-organization",
>           "x-environment": "production",
>           "x-client-secret": "env.UPSTREAM_CLIENT_SECRET"
>         }
>       }
>     }
>   }
> }
> ```

#### Dynamic Headers (Per Request)

## Custom Headers (cont. 1)

Send custom headers with individual requests using the x-bf-eh-* prefix. Headers are automatically propagated to the provider after stripping the prefix. This is useful for request-specific metadata, user identification, or custom tracking information.

```bash theme={null}
curl --location 'http://localhost:8080/v1/chat/completions' \
--header 'Content-Type: application/json' \
--header 'x-bf-eh-user-id: user-123' \
--header 'x-bf-eh-tracking-id: trace-456' \
--data '{
    "model": "openai/gpt-4o-mini",
    "messages": [
        {"role": "user", "content": "Hello!"}
    ]
}'
```

The x-bf-eh- prefix is stripped before forwarding, so x-bf-eh-user-id becomes user-id in the request to the provider.

Example use cases:

* User identification: x-bf-eh-user-id, x-bf-eh-tenant-id
* Request tracking: x-bf-eh-correlation-id, x-bf-eh-trace-id
* Custom metadata: x-bf-eh-department, x-bf-eh-cost-center
* A/B testing: x-bf-eh-experiment-id, x-bf-eh-variant

#### Security Denylist

Bifrost maintains a security denylist of headers that are never forwarded to providers, regardless of configuration:

```go theme={null}
denylist := map[string]bool{
    "proxy-authorization": true,
    "cookie":              true,
    "host":                true,
    "content-length":      true,
    "connection":          true,
    "transfer-encoding":   true,

    // prevent auth/key overrides via x-bf-eh-*
    "x-api-key":      true,
    "x-goog-api-key": true,
    "x-bf-api-key":   true,
    "x-bf-vk":        true,
}
```

This denylist is applied to both static and dynamic headers to prevent security vulnerabilities.

#### Beta Header Overrides

For Anthropic-family providers (Anthropic, Vertex, Bedrock, Azure), Bifrost maintains a default support matrix for anthropic-beta headers. You can override these defaults per provider when upstream support changes before Bifrost updates its defaults.
