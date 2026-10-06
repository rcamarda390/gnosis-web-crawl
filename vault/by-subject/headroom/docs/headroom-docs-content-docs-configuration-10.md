---
title: "Configuration: Custom Model Configuration"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Configuration: Custom Model Configuration."
relates_to: ["headroom-docs-content-docs-configuration", "headroom-docs-content-docs-configuration-9", "headroom-docs-content-docs-configuration-11"]
---

# Configuration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Configuration: Custom Model Configuration.

## Custom Model Configuration

Configure context limits and pricing for new or custom models:

```json
{
  "anthropic": {
    "context_limits": {
      "claude-4-opus-20250301": 200000,
      "claude-custom-finetune": 128000
    },
    "pricing": {
      "claude-4-opus-20250301": {
        "input": 15.00,
        "output": 75.00,
        "cached_input": 1.50
      }
    }
  },
  "openai": {
    "context_limits": {
      "ft:gpt-4o:my-org": 128000,
      "my-private-deployment": 200000
    },
    "pricing": {
      "my-private-deployment": [5.00, 15.00]
    }
  }
}
```

Save as `${HEADROOM_CONFIG_DIR}/models.json` (defaults to
`~/.headroom/config/models.json`), or set `HEADROOM_MODEL_LIMITS` to a
JSON string or file path. Installs that still have
`~/.headroom/models.json` (the legacy location) continue to work.

<Callout type="info">
  Configure **models Headroom can't already look up** — fine-tunes, private
  deployments, gateway aliases. Public models are resolved from LiteLLM (see
  below), so pinning one here means maintaining a number yourself that would
  otherwise stay current on its own.
</Callout>

## Where limits and prices come from

Headroom consults the **installed LiteLLM model database** (`litellm.model_cost`)
for public model metadata. That data ships with the LiteLLM package rather than
being fetched at runtime, so it is as current as your installed LiteLLM version
and refreshes when you upgrade it. Nothing here makes a network call.

Limits and prices do **not** use the same precedence. Both are first-match-wins:

**Context limits**

1. **Explicit configuration and the built-in table**, checked together — they are
   merged into one mapping, so an exact match in either returns immediately, then
   partial/prefix matches.
2. **LiteLLM** (`max_input_tokens`) — reached only for models the previous step
   didn't match.
3. **Pattern inference**, then a generic default.

**Pricing**

1. **Explicit configuration** — a value you configured is a decision, so it beats
   everything below.
2. **LiteLLM.**
3. **Built-in table**, then pattern inference, then a generic default.

<Callout type="warn">
  The asymmetry is deliberate, not an oversight. For limits, a built-in entry
  outranks LiteLLM because LiteLLM reports a model's maximum *capability* while
  Headroom needs its *effective default*. `claude-sonnet-4-20250514` is the
  concrete case: LiteLLM reports 1,000,000, but that window is an opt-in beta, so
  the built-in 200,000 is the safe assumption for a client that has not enabled
  it. Pricing has no equivalent capability-vs-default split, so there LiteLLM
  wins outright.
</Callout>

Limits are an **input** budget (`max_input_tokens`), not the total window: `gpt-5`
resolves to 272K input, not the 400K total (272K in + 128K out).

LiteLLM also resolves gateway-routed names — `azure/...`, `bedrock/...`,
`vertex_ai/...`, `groq/...` — which the built-in tables never covered.

The built-in tables additionally cover installs where LiteLLM is unavailable: the
dependency is gated `python_version < '3.14'`.

## Pattern-Based Inference

Models that reach step 3 and match no table entry are inferred from naming
patterns:

| Pattern | Inferred Settings |
|---------|-------------------|
| `*opus*` | 200K context, Opus-tier pricing |
| `*sonnet*` | 200K context, Sonnet-tier pricing |
| `*haiku*` | 200K context, Haiku-tier pricing |
| `gpt-4o*` | 128K context, GPT-4o pricing |
| `gpt-4.1*` | ~1M context, GPT-4.1 pricing |
| `gpt-5*` | 272K input, GPT-5 pricing |
| `o1*`, `o3*`, `o4*` | 200K context, reasoning model pricing |

Matching prefers the **most specific** prefix, so `gpt-4.1` is not treated as
`gpt-4` (which would give it an 8K limit and legacy `gpt-4` pricing).
