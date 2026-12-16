---
title: "Providers: POST /api/providers"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: POST /api/providers."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-8.md
  - by-subject/bifrost-api/general/bifrost-api-providers-10.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: POST /api/providers.

## POST /api/providers

Add a new provider

Adds a new provider with the specified configuration.
Setting network_config.base_url or network_config.allow_private_network requires a
genuinely authenticated admin session - it is refused with 403 if dashboard
authentication is disabled or unconfigured, even though other management endpoints
remain reachable in that state. allow_private_network is guarded even without a base
URL, because it also governs which addresses key-level URLs (Ollama/SGL/VLLM) may reach.
The same applies to settings that let a third party read credentials in flight:
proxy_config.url, proxy_config.ca_cert_pem, network_config.ca_cert_pem,
network_config.insecure_skip_verify, and any absolute (scheme and host)
custom_provider_config.request_path_overrides value.

Operation ID: addProvider. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/providers: request body

Required: yes.

Content type: application/json. Schema: AddProviderRequest
Add provider request. Keys are managed separately via /api/providers/{provider}/keys.

## POST /api/providers: request body (cont. 1)

- provider: ModelProvider, required. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
- network_config: NetworkConfig. Network configuration for provider connections
  - base_url: string. Base URL for the provider (optional). For Bedrock, only the host is used, as the bedrock-runtime host for all inference; a key's bedrock_key_config.endpoints.runtime takes precedence.
  - extra_headers: object, map of string to string. Additional headers to include in requests. A value may be a literal, an env.VAR_NAME reference, or a vault.path reference; references are resolved at load time and only the reference is stored. Literal values are masked in API responses while env/vault references stay visible as references; on update, a masked value sent back under the same header name keeps the stored value, while a masked value under a new or renamed header, or on provider create, is rejected with 400.
  - extra_headers_secret_vars: object, map of string to one of: string, object. Response only. The same headers as extra_headers, as SecretVar objects (value, ref, type) so clients can tell literals from env/vault references without parsing prefixes. Literal values are <REDACTED>. Ignored on input; send extra_headers to change headers.
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
