---
title: "Aperture configuration reference: Hook grants (cont. 4)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Hook grants (cont. 4)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-18.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-20.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Hook grants (cont. 4).

## Hook grants (cont. 4)

| Field            | Description                                                                                                                                                                                                                                      |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| estimated_cost | Dollar cost estimate, pricing basis, and token usage breakdown.                                                                                                                                                                                  |
| grants         | Non-Aperture app capabilities from the user's grants (custom capabilities).                                                                                                                                                                      |
| quotas         | Current state of all quota buckets that applied to this request.                                                                                                                                                                                 |
| revisions      | Each version of the request and response that a hook received before it changed or blocked it. Refer to [revisions][ar-revisions].                                                                                                               |

#### estimated_cost

Includes the dollar cost estimate, the pricing basis used, and a token usage breakdown. These fields appear inside the metadata object of the hook payload:

```json
{
  "models": "**",
  "send_hooks": [
    {
      "name": "audit",
      "events": ["tool_call_entire_request"],
      "send": ["tools", "estimated_cost"],
    },
  ],
}
```

## Hook grants (cont. 5)

The hook receives the cost data inside metadata. The cost_basis identifies the pricing lookup entry. The dollar amount and token counts below illustrate the payload structure, not a price quote:

```json
{
  "metadata": {
    "login_name": "user@example.com",
    "...": "...",
    "estimated_cost": {
      "dollars": 0.0342,
      "cost_basis": "anthropic/claude-sonnet-4-6",
      "usage": {
        "input_tokens": 1500,
        "output_tokens": 800,
        "cached_tokens": 200,
        "reasoning_tokens": 0
      }
    }
  },
  "tool_calls": [...]
}
```

#### grants

Includes any non-Aperture app capabilities from the user's grants. This lets external systems (policy engines, audit logs) access custom capabilities attached to the user. The grants data appears inside the metadata object:

```json
{
  "src": ["alice@example.com"],
  "app": {
    "tailscale.com/cap/aperture": [
      { "models": "**" },
      {
        "send_hooks": [
          {
            "name": "policy-engine",
            "events": ["entire_request"],
            "send": ["estimated_cost", "grants"],
          },
        ],
      },
    ],
    "mycompany.com/cap/policy": [
      {"tier": "enterprise", "max_context": 200000},
    ],
  },
}
```

The hook receives the custom capabilities inside metadata:

```json
{
  "metadata": {
    "login_name": "alice@example.com",
    "...": "...",
    "grants": {
      "mycompany.com/cap/policy": [
        {"tier": "enterprise", "max_context": 200000}
      ]
    },
    "estimated_cost": { "..." }
  }
}
```

#### quotas

Includes the current state of all quota buckets that applied to the request. The quotas data appears inside the metadata object:

```json
"send": ["tools", "quotas"]
```

The hook receives the bucket state inside metadata:
