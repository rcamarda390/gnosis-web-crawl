---
title: "Schema Reference: agents"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Schema Reference: agents."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-4.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-6.md
---

# Schema Reference

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Schema Reference: agents.

## agents

Declare A2A registrations in the top-level agents array. Registrations are reconciled by name at startup; see [registration and source-of-truth behavior](https://docs.getbifrost.ai/features/agent-gateway/registration.md#register-from-deployment-configuration).

| Field | Type | Default | Description |
| - | - | - | - |
| name | string | Required | Registration name used in gateway routes. |
| agent_card_url | string | Required | Absolute HTTP(S) agent card URL. |
| enabled | boolean | true | Enable the registration. |
| allow_by_default | boolean | false | Allow identified callers without an explicit agent grant. |
| credential_origins | array of strings | [] | Up to 32 unique additional runtime origins. Include scheme and optional port, without a path, userinfo, query, or fragment. The card origin is automatically permitted. |
| discovery_auth | object | None | Authentication and TLS settings for card discovery. |
| runtime_auth | object | None | Authentication and TLS settings for runtime requests. |
| forward_accepted_credential | boolean | false | Forward the accepted caller credential to the agent. |
| forward_accepted_credential_overrides_auth | boolean | false | Prefer the forwarded credential on a header collision. |
| virtual_key_ids | array of strings | [] | Exact set of virtual keys granted access to this registration. |

For a card at https://cards.example.com/.well-known/agent-card.json advertising https://research.internal:9000, configure both the network permission and the additional origin:

```json theme={null}
{
  "client": {
    "a2a_private_allowlist": ["research.internal"]
  },
  "agents": [
    {
      "name": "library-research",
      "agent_card_url": "https://cards.example.com/.well-known/agent-card.json",
      "credential_origins": ["https://research.internal:9000"]
    }
  ]
}
```

## agents (cont. 1)

Origin approval applies even without configured runtime credentials. It does not grant private-network access. See [Additional agent endpoints](https://docs.getbifrost.ai/features/agent-gateway/authentication.md#additional-agent-endpoints) for authentication examples and the dashboard equivalent.

## providers

Keyed by provider name. Each entry contains a keys array and optional network_config, concurrency_and_buffer_size, proxy_config.

Supported provider keys: anthropic, azure, bedrock, bedrock_mantle, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, minimax, byteplus, baseten, kimchi, soniox.

Full documentation: [Provider Setup](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers.md).

## governance

Seeds governance resources at startup. All sub-keys are optional arrays.

| Sub-key | Description |
| - | - |
| auth_config | Admin username/password auth for the dashboard |
| virtual_keys | Scoped API tokens with provider/model allowlists |
| budgets | Spend caps in USD over a rolling window |
| rate_limits | Request and token rate limits |
| customers | Customer entities (attach budgets/rate limits) |
| teams | Team entities (attach to customers and rate limits; budgets attach to teams through budgets[].team_id) |
| routing_rules | CEL-based dynamic provider/model routing |
| pricing_overrides | Scoped per-model pricing overrides |
| model_configs | Per-model rate limit and budget configurations |
| projects | Projects: access gates and accounting scopes that requests opt into, with budgets divisible between members *(enterprise only)* |

Full documentation: [Governance](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-governance.md).

## guardrails_config

Enterprise-only. Two sub-keys: guardrail_providers (array) and guardrail_rules (array).

Full documentation: [Guardrails](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails.md).
