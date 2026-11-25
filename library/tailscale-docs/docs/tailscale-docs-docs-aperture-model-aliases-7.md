---
title: "Model aliases: Hooks"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/model-aliases.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Model aliases: Hooks."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-6.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-8.md
---

# Model aliases

> Source: https://tailscale.com/docs/aperture/model-aliases.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Model aliases: Hooks.

## Hooks

Model-scoped webhooks evaluate the resolved destination model rather than the alias name. When Aperture matches hooks, it uses the destination FQN.

Keep the following behaviors in mind:

* Hook scoping: A grant with send_hooks scoped to a model pattern matches only when the resolved destination matches that pattern. Hooks without a models restriction match every model the user can access.
* Hook payload metadata: The hook metadata and model field reflect the rewritten destination model, not the alias name. If your hook inspects the model name, configure it to expect the destination FQN.
* Request body capture: If a hook includes request_body in its send list, the hook receives the rewritten JSON request containing the destination model.
* Hook definitions: Defining a hook in the top-level hooks map does not attach it to requests. You must attach the hook through a grant's send_hooks array.

Hooks are policy and monitoring tools. They cannot alter routing or redirect an alias to a different destination. For hook setup, refer to [Hooks][docs-hooks-config].

## Policy integration example

The following configuration fragment demonstrates how grants, quotas, and hooks interact for the claude-opus-5-5 multi-destination alias.

Before using this example, define daily:<user> under top-level quotas and a hook named audit under top-level hooks. For setup, refer to [quotas][docs-quotas-config] and [hooks][docs-hooks-config]. Substitute your existing bucket and hook names. In the provider-switching recipe's grant, add the quotas and send_hooks fields shown below to its three model capabilities. Keep the existing src and role. Do not add a second grants key.

```json
{
  "grants": [
    {
      "src": ["alice@example.com"],
      "app": {
        "tailscale.com/cap/aperture": [
          { "role": "user" },
          {
            "models": "vercel/anthropic/claude-opus-5.5",
            "quotas": [{ "bucket": "daily:<user>" }],
            "send_hooks": [
              {
                "name": "audit",
                "events": ["entire_request"],
                "send": ["estimated_cost"]
              }
            ]
          },
          {
            "models": "bedrock_mantle/anthropic.claude-opus-5-5",
            "quotas": [{ "bucket": "daily:<user>" }],
            "send_hooks": [
              {
                "name": "audit",
                "events": ["entire_request"],
                "send": ["estimated_cost"]
              }
            ]
          },
          {
            "models": "anthropic/claude-opus-5-5",
            "quotas": [{ "bucket": "daily:<user>" }],
            "send_hooks": [
              {
                "name": "audit",
                "events": ["entire_request"],
                "send": ["estimated_cost"]
              }
            ]
          }
        ]
      }
    }
  ]
}
```

In this example:

## Policy integration example (cont. 1)

* All three destinations attach to the same daily:<user> bucket, preserving quota tracking across provider switches.
* All three destinations trigger the audit hook on completion, sending cost metrics without exposing prompt contents.
* If you opt into request_body in send_hooks, the webhook receives the rewritten request containing the concrete destination model.
