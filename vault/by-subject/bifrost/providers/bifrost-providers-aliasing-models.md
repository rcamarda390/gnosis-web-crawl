---
title: "Aliasing Models"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/aliasing-models.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Aliasing Models."
relates_to: ["bifrost-providers-aliasing-models-2"]
---

# Aliasing Models

> Source: https://docs.getbifrost.ai/providers/aliasing-models.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Aliasing Models.

> Map arbitrary model names to any target identifier using static key-level aliases or dynamic routing rules.

## Overview

Model aliasing lets you decouple the model name your application sends from the identifier Bifrost actually uses when calling a provider. You can:

* Send `"best-model"` and have Bifrost resolve it to whatever model you've decided is best - without touching your application code
* Map a single logical name like `"gpt-4o"` to a provider-specific deployment name, inference profile ARN, or fine-tuned model ID
* Give different teams different underlying models behind the same name

There are two aliasing mechanisms, and they operate at different layers:

| | Static Aliases | Dynamic Aliases (Routing Rules) |
| - | - | - |
| **Where configured** | On a provider key | On routing rules, scoped to VK / Team / Customer / Global |
| **When applied** | After key selection, before the provider API call | At request time, before key selection |
| **Scope** | Per-key | Per-VK, per-team, per-customer, or global |
| **Condition-based** | No - always resolves | Yes - CEL expression controls when it fires |

***

## Static Aliasing

<Info>Static aliasing is available in **Bifrost v1.5.0-prerelease2 and above**.</Info>

Static aliases are configured directly on a provider key. Every request that is served by that key will have its model name resolved through the alias map before the request reaches the provider API.

## How it works

1. Your application sends a request with `model: "best-model"`
2. Bifrost selects a key that supports `"best-model"` (alias names are treated as model identifiers for key selection and allowlists)
3. Before calling the provider, Bifrost resolves `"best-model"` → `"gpt-4o-2024-11-20"` using that key's `aliases` map
4. The provider receives `"gpt-4o-2024-11-20"` - your application never needs to know

## Configuration

Add an `aliases` object to any key in `config.json`:

```json theme={null}
{
  "providers": {
    "openai": {
      "keys": [
        {
          "value": "env.OPENAI_API_KEY",
          "models": ["*"],
          "aliases": {
            "best-model": "gpt-4o-2024-11-20",
            "fast-model": "gpt-4o-mini",
            "embedder": "text-embedding-3-large"
          }
        }
      ]
    }
  }
}
```

You can also add aliases via the provider keys API:

```bash theme={null}
curl -X POST http://localhost:8080/api/providers/openai/keys \
  -H "Content-Type: application/json" \
  -d '{
    "value": "env.OPENAI_API_KEY",
    "models": ["*"],
    "aliases": {
      "best-model": "gpt-4o-2024-11-20",
      "fast-model": "gpt-4o-mini"
    }
  }'
```

Each alias maps the name your application sends to either a plain target string (the simplest form) or an object that additionally tags the alias with the canonical name used for pricing/logs, the model family used for provider routing, and any provider-specific overrides. The shorthand and the rich object form are interchangeable - both are accepted on the wire.

```json theme={null}
{
  "aliases": {
    "fast-model": "gpt-4o-mini",
    "best-model": {
      "model_id": "12345-azure-deployment",
      "model_name": "claude-sonnet-4-5",
      "model_family": "anthropic",
      "description": "Claude Sonnet 4.5 on our Azure tenant",
      "api_version": "2024-10-21",
      "endpoint": "env.AZURE_SECONDARY_ENDPOINT"
    }
  }
}
```
