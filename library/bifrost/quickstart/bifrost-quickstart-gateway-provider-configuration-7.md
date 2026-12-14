---
title: "Provider Configuration: Custom Headers (cont. 2)"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Configuration: Custom Headers (cont. 2)."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration-6.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration-8.md
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Configuration: Custom Headers (cont. 2).

## Custom Headers (cont. 2)

TypeSafe, custom providers built on it, and Databricks have one entry, typesafe-danger-zone-images: the TypeSafe-Danger-Zone-Images header Bifrost adds to image and box requests, supported by default. See [TypeSafe: Images and Box](by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md) and [Databricks: System One models](by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks.md).

> [tab] Using Web UI
>
> 1. Navigate to "Model Providers" → "Configurations" → select your provider → "Beta Headers" tab
> 2. Each known beta header shows its default support status
> 3. Use the override dropdown to set Enabled, Disabled, or Default (use built-in defaults)
> 4. Save configuration

> [tab] Using API
>
> ```bash theme={null}
> curl --location --request PUT 'http://localhost:8080/api/providers/vertex' \
> --header 'Content-Type: application/json' \
> --data '{
>     "network_config": {
>         "beta_header_overrides": {
>             "redact-thinking-": true,
>             "fast-mode-": false
>         }
>     }
> }'
> ```

> [tab] Using config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "vertex": {
>       "network_config": {
>         "beta_header_overrides": {
>           "redact-thinking-": true,
>           "fast-mode-": false
>         }
>       }
>     }
>   }
> }
> ```

Override keys are beta header prefixes (e.g. "redact-thinking-"), not full header values. This ensures overrides apply regardless of date-versioned header bumps. See the full support matrix in the [Anthropic provider docs](by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic.md).

## Setting Up a Proxy

Route requests through proxies for compliance, security, or geographic requirements. This example shows both HTTP proxy for OpenAI and authenticated SOCKS5 proxy for Anthropic, useful for corporate environments or regional access.

> [tab] Using Web UI
>
> Proxy Configuration Interface
>
> 1. Navigate to "Model Providers" → "Configurations" → {Provider} → "Provider level configuration" → "Proxy config"
> 2. Select Proxy Type: HTTP or SOCKS5
> 3. Set Proxy URL: http://localhost:8000
> 4. Add credentials if needed (username/password)
> 5. Save configuration

> [tab] Using API
>
> ```bash theme={null}
> # HTTP proxy for OpenAI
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
>     "proxy_config": {
>         "type": "http",
>         "url": "http://localhost:8000"
>     }
> }'
>
> # SOCKS5 proxy with authentication for Anthropic
> curl --location 'http://localhost:8080/api/providers' \
> --header 'Content-Type: application/json' \
> --data '{
>     "provider": "anthropic",
>     "keys": [
>         {
>             "name": "anthropic-key-1",
>             "value": "env.ANTHROPIC_API_KEY",
>             "models": ["*"],
>             "weight": 1.0
>         }
>     ],
>     "proxy_config": {
>         "type": "socks5",
>         "url": "http://localhost:8000",
>         "username": "user",
>         "password": "password"
>     }
> }'
> ```
