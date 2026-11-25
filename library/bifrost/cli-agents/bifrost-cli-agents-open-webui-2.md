---
title: "Open WebUI: Per-User Attribution with OAuth/SSO"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/open-webui.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Open WebUI: Per-User Attribution with OAuth/SSO."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-open-webui.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-open-webui-3.md
---

# Open WebUI

> Source: https://docs.getbifrost.ai/cli-agents/open-webui.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Open WebUI: Per-User Attribution with OAuth/SSO.

## Per-User Attribution with OAuth/SSO

If Open WebUI uses OAuth/SSO and you want Bifrost to attribute requests to the signed-in user, configure Open WebUI to request an access token with the audience that Bifrost trusts. This usually means adding a delegated scope for that audience to Open WebUI's OAuth scopes.

The bearer token forwarded by Open WebUI should be issued for the audience configured in Bifrost. Some identity providers issue tokens for a default service unless you explicitly request the delegated scope for the audience Bifrost expects.

### Configure the OAuth Scope

1. In your OAuth/OIDC provider, create or configure the audience for the Open WebUI-to-Bifrost integration.
2. Define or identify the delegated user scope for that audience in your identity provider.
3. Add that audience scope to Open WebUI's OAUTH_SCOPES environment variable alongside the normal identity scopes, such as openid, profile, email, and offline_access when supported.
4. Ensure Bifrost's [enterprise OIDC/SSO](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md) configuration trusts the same issuer and audience.
5. Restart Open WebUI and sign in again so Open WebUI obtains a fresh token.

Example:

```bash theme={null}
OAUTH_SCOPES="openid profile email offline_access <your-audience-scope>"
```

After this, the bearer token that Open WebUI forwards to Bifrost should contain the expected issuer, audience, and user claims for attribution. The exact audience scope format depends on your identity provider.

## Model Selection

Open WebUI displays models fetched from Bifrost or those you add to the Model IDs allowlist. Use Bifrost model IDs in provider/model format to access any configured provider:

* Use powerful models like openai/gpt-5 or anthropic/claude-sonnet-4-5-20250929 for complex conversations
* Use fast models like groq/llama-3.3-70b-versatile for quick responses

## Using Multiple Providers

Bifrost routes requests to the correct provider based on the model name. Use the provider/model-name format to access any configured provider through the single /v1 endpoint:

```
anthropic/claude-sonnet-4-5-20250929
openai/gpt-5
gemini/gemini-2.5-pro
mistral/mistral-large-latest
```

### Supported Providers

Bifrost supports the following providers with the provider/model-name format:

openai, azure, gemini, vertex, bedrock, mistral, groq, cerebras, deepseek, cohere, perplexity, xai, ollama, openrouter, huggingface, nebius, parasail, replicate, vllm, sgl

> [!NOTE]
>
> Open WebUI connects to Bifrost via a single OpenAI-compatible endpoint. Bifrost handles routing to the correct provider based on the model name - no per-provider configuration needed in Open WebUI.

## Multimodality

Open WebUI supports image generation and vision (image understanding). You can use Bifrost for both.

### Image Generation

Set a Bifrost provider/model as your image inference engine for DALL·E-style image generation:

1. Go to ⚙️ Admin Settings → Settings → Images
2. Set Image Generation Engine to Open AI
3. Configure:
   * API Endpoint URL: http://localhost:8080/v1 (or your Bifrost host + /v1)
   * API Key: Your Bifrost virtual key if authentication is enabled
   * Model: Bifrost model ID in provider/model format (e.g. openai/dall-e-3, openai/gpt-image-1)

Bifrost routes image generation requests to the configured provider. Use any image-capable model in your Bifrost configuration (OpenAI DALL·E, GPT-Image, or other providers that support /v1/images/generations).

Image generation setup in Open WebUI Admin Settings

### Vision (Image Understanding)

Chat models that support vision (e.g. openai/gpt-4o, anthropic/claude-sonnet-4-5) work through your main Bifrost connection. When you select a vision-capable model in the chat selector, you can attach images to your messages - Open WebUI sends them to Bifrost, which routes to the correct provider.

## Docker Networking

Choose the correct URL for your setup:

| Setup | URL |
| - | - |
| Open WebUI and Bifrost on same host | http://localhost:8080/v1 |
| Open WebUI in Docker, Bifrost on host | http://host.docker.internal:8080/v1 |
| Both in same Docker network | http://bifrost-container-name:8080/v1 |
