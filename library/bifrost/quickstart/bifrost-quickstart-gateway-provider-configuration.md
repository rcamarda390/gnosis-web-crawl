---
title: "Provider Configuration"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Configuration."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration-2.md
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Configuration.

> Configure multiple AI providers for custom concurrency, queue sizes, proxy settings, and more.

## Multi-Provider Setup

Configure multiple providers to seamlessly switch between them. This example shows how to configure OpenAI, Anthropic, and Mistral providers.

> [tab] Using Web UI
>
> Provider Configuration Interface
>
> 1. Go to [http://localhost:8080](http://localhost:8080)
> 2. Navigate to "Model Providers" in the sidebar
> 3. Select provider and configure keys

> [tab] Using API
>
> ```bash theme={null}
> # Add OpenAI provider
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
>     ]
> }'
>
> # Add Anthropic provider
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
>     ]
> }'
>
> # Add vLLM (self-hosted OpenAI-compatible server)
> curl --location 'http://localhost:8080/api/providers' \
> --header 'Content-Type: application/json' \
> --data '{
>     "provider": "vllm-local",
>     "keys": [
>         {
>             "name": "vllm-key-1",
>             "value": "dummy",
>             "models": ["*"],
>             "weight": 1.0
>         }
>     ],
>     "network_config": {
>         "base_url": "http://vllm-endpoint:8000",
>         "default_request_timeout_in_seconds": 60
>     },
>     "custom_provider_config": {
>         "base_provider_type": "openai",
>         "allowed_requests": {
>             "chat_completion": true,
>             "chat_completion_stream": true
>         }
>     }
> }'
> ```

## Multi-Provider Setup (cont. 1)

> [tab] Using config.json
>
> > [!NOTE]
> >
> > Each key in a provider needs to have a unique name.
>
> ```json theme={null}
> {
>   "providers": {
>     "openai": {
>       "keys": [
>         {
>           "name": "openai-key",
>           "value": "env.OPENAI_API_KEY",
>           "models": ["*"],
>           "weight": 1.0
>         }
>       ]
>     },
>     "anthropic": {
>       "keys": [
>         {
>           "name": "anthropic-key",
>           "value": "env.ANTHROPIC_API_KEY",
>           "models": ["*"],
>           "weight": 1.0
>         }
>       ]
>     },
>     "vllm-local": {
>       "keys": [
>         {
>           "name": "vllm-key",
>           "value": "dummy",
>           "models": ["*"],
>           "weight": 1.0
>         }
>       ],
>       "network_config": {
>         "base_url": "http://vllm-endpoint:8000",
>         "default_request_timeout_in_seconds": 60
>       },
>       "custom_provider_config": {
>         "base_provider_type": "openai",
>         "allowed_requests": {
>           "chat_completion": true,
>           "chat_completion_stream": true
>         }
>       }
>     }
>   }
> }
> ```

> [!TIP]
>
> Kubernetes DNS (only for custom endpoint): When running in Kubernetes, use fully qualified domain names (FQDN) like http://<service>.<namespace>.svc.cluster.local:8000 for cross-namespace custom endpoints. Short names like http://<service>:8000 only work within the same namespace.

> [!TIP]
>
> Air-gapped or self-signed certificates: If your custom provider uses HTTPS
> with a self-signed or internal CA certificate, add `"insecure_skip_verify":
>     true or "ca_cert_pem": "-----BEGIN CERTIFICATE-----\n...\n-----END
>     CERTIFICATE-----" to network_config`. See [Custom Providers -
> TLS](https://docs.getbifrost.ai/providers/custom-providers.md#tls-for-self-signed-or-internal-certificates)
> for details.
