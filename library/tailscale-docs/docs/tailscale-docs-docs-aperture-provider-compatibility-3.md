---
title: "Provider configuration: Cost basis"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/provider-compatibility.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Provider configuration: Cost basis."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-provider-compatibility.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-provider-compatibility-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-provider-compatibility-4.md
---

# Provider configuration

> Source: https://tailscale.com/docs/aperture/provider-compatibility.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider configuration: Cost basis.

## Cost basis

Aperture estimates the dollar cost of each LLM request. It uses these estimates for quota deductions, hook metadata, and per-model pricing on the [Models page][docs-chat-models] in Chat.

Aperture auto-infers pricing in two steps. It first checks the baseurl host against known gateway hosts. openrouter.ai maps to openrouter, and ai-gateway.vercel.sh maps to vercel. If the host does not match, Aperture falls back to the provider's compatibility flags. For example, anthropic_messages maps to Anthropic pricing.

Set cost_basis explicitly for a regional price source, such as bedrock-eu or azure-eu, or for a custom gateway host.

Use vertex for Gemini Enterprise Agent Platform and azure for both Microsoft Foundry provider types. Generic and self-hosted providers have no dedicated pricing source. With default Chat Completions compatibility, they fall back to openai. Use a [model cost map][ar-model-cost-map] when their model names are absent from that pricing source.

| cost_basis value | Pricing source                                |
| ------------------ | --------------------------------------------- |
| anthropic        | Anthropic API list prices                     |
| openai           | OpenAI API list prices                        |
| google           | Google Gemini API list prices                 |
| bedrock          | AWS Bedrock pricing (US rates, default)       |
| bedrock-us       | AWS Bedrock US-region pricing                 |
| bedrock-eu       | AWS Bedrock EU-region pricing                 |
| bedrock-ap       | AWS Bedrock AP-region pricing (uses US rates) |
| vertex           | Gemini Enterprise Agent Platform pricing      |
| azure            | Azure OpenAI standard pricing                 |
| azure-eu         | Azure OpenAI EU-region pricing                |
| openrouter       | OpenRouter pricing                            |
| vercel           | Vercel AI Gateway pricing                     |

## Cost basis (cont. 1)

To disable auto-inference globally, set auto_cost_basis to false at the top level of the configuration.

```json
{
  "auto_cost_basis": false,
  "providers": {
    "anthropic": {
      "cost_basis": "anthropic"
    }
  }
}
```

When auto_cost_basis is false, Aperture estimates token costs only for providers with an explicit cost_basis. Costs reported directly by the upstream gateway remain available.
