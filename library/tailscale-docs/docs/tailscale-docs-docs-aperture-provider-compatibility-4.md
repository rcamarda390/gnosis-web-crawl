---
title: "Provider configuration: Model cost map"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/provider-compatibility.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Provider configuration: Model cost map."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-provider-compatibility.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-provider-compatibility-3.md
---

# Provider configuration

> Source: https://tailscale.com/docs/aperture/provider-compatibility.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider configuration: Model cost map.

## Model cost map

If a model is missing from the pricing database, use model_cost_map to map its name to a known model:

```json
{
  "providers": {
    "anthropic": {
      "cost_basis": "anthropic",
      "model_cost_map": [
        {"match": "custom-opus-*", "as": "claude-opus-4-8"},
        {"match": "claude-*-preview*", "as": "claude-sonnet-4-6", "adjustment": 1.1}
      ]
    }
  }
}
```

This example prices hypothetical custom-opus-* models with the claude-opus-4-8 pricing entry. It prices preview models with the claude-sonnet-4-6 pricing entry and a 10% markup. These are illustrative estimates, not a claim that the models have equivalent prices. Choose a pricing target and adjustment appropriate for your upstream model.

Each entry accepts the following fields:

| Field        | Type   | Default    | Description                                                                                                                                                        |
| ------------ | ------ | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| match      | string | (required) | Glob pattern against the model name. Uses Go's path.Match syntax, where * matches any sequence of non-separator characters and ? matches a single character. |
| as         | string | (required) | Replacement model name for the pricing lookup.                                                                                                                     |
| adjustment | float  | 1.0      | Price multiplier. A value of 1.5 marks up 50%.                                                                                                                   |

Aperture uses the first matching entry.

## Related

* For the complete configuration schema, refer to the [Aperture configuration reference][docs-aperture-configuration].
* For step-by-step provider setup instructions, refer to the [set up LLM providers][docs-set-up-providers] guides.
* For instructions on configuring coding agents to connect through Aperture, refer to the [set up LLM clients][docs-use-your-tools] guides.
* For automated client configuration, refer to the [Aperture CLI][docs-cli].
* For connection and request failures, refer to [Troubleshooting Aperture][docs-troubleshooting].

[ar-model-cost-map]: #model-cost-map

[docs-aperture-configuration]: /docs/aperture/configuration

[docs-cli]: /docs/aperture/cli

[docs-set-up-providers]: /docs/aperture/set-up-providers

[docs-troubleshooting]: /docs/aperture/troubleshooting

[docs-use-passthrough-mode]: /docs/aperture/how-to/use-passthrough-mode

[docs-use-your-tools]: /docs/aperture/use-your-tools

[docs-chat-models]: /docs/aperture/reference/chat#models

[docs-client-matrix]: /docs/aperture/reference/supported-providers-clients#clients-and-agent-harnesses

[docs-compatibility-limitations]: /docs/aperture/reference/supported-providers-clients#limitations

[docs-other-integrations]: /docs/aperture/reference/supported-providers-clients#other-providers-and-clients

[docs-provider-matrix]: /docs/aperture/reference/supported-providers-clients#provider-matrix
