---
title: "Provider Setup"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Provider Setup."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers-2.md
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider Setup.

> Configure LLM providers in config.json - API keys, cloud-native auth, per-provider network settings, and self-hosted endpoints

All providers are configured under providers in config.json. Each provider entry contains a keys array where every key has a name, value, models, and weight, plus optional provider-specific config objects.

> [!NOTE]
>
> In DB-backed deployments, provider entries from config.json are reconciled into the config store at startup. The default source_of_truth: "split" mode preserves UI/API edits while matching file-backed providers are unchanged. With source_of_truth: "config.json", a present providers section is authoritative and prunes DB-only providers or keys. See [Source of Truth & Reconciliation](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md).

Supplying credentials:

Use the env. prefix to reference environment variables - never put API keys directly in config.json:

```json theme={null}
{
  "providers": {
    "openai": {
      "keys": [
        {
          "name": "primary",
          "value": "env.OPENAI_API_KEY",
          "models": ["*"],
          "weight": 1.0
        }
      ]
    }
  }
}
```

## Common Provider Fields

Every key object supports these fields:

| Field | Type | Description |
| - | - | - |
| name | string | Unique name for this key (used in logs and virtual key pin) |
| value | string | API key value or env.VAR_NAME reference |
| models | array | Models this key serves. ["*"] = all models |
| weight | float | Load balancing weight. Higher = more traffic |
| enabled | boolean | Set to false to keep the key configured but skip it during key selection. Same as the Enabled toggle in the UI. New keys default to true; omitting it on an existing key keeps the stored value (for example a UI toggle) |
| aliases | object | Map logical name → actual model name for this key |
| use_for_batch_api | boolean | Mark key as eligible for batch API calls |
| service_tier | string | Service tier sent on chat completions and responses requests this key serves, in place of any service_tier the request sets; the request's own tier applies only when neither the key nor the alias sets one. An alias's service_tier overrides the key's. Allowed values by provider: openai auto, default, flex, priority, fast, ultrafast; azure auto, default, flex, priority; anthropic auto, default; vertex and gemini default, flex, priority. Other providers reject it. A provider still drops a tier the requested model does not support |
| oauth_key_config | object | Mint the bearer from an OAuth token endpoint instead of carrying a static value. openai and custom providers on the openai base only. See below |
