---
title: "Aperture configuration reference: quotas (cont. 4)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: quotas (cont. 4)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-14.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-16.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: quotas (cont. 4).

## quotas (cont. 4)

The opus:<user> quota applies only when the request targets an Opus model. Other models are unmetered.

##### Combine per-user and shared quotas

Charge each request against both a personal budget and a shared team pool:

```json
"quotas": {
  "daily:<user>": {
    "capacity": "$10.00",
    "rate": "$5.00/day",
    "on_exceed": "reject",
  },
  "team-monthly": {
    "capacity": "$500.00",
    "rate": "$500.00/month",
    "on_exceed": "reject",
  },
},
"grants": [
  {
    "src": ["*"],
    "app": {
      "tailscale.com/cap/aperture": [
        { "role": "user" },
        {
          "models": "**",
          "quotas": [
            {"bucket": "daily:<user>"},
            {"bucket": "team-monthly"},
          ],
        },
      ],
    },
  },
]
```

In this example, every request deducts from both the user's daily bucket and the shared team-monthly bucket. Aperture blocks a user who exhausts either bucket.

## hooks

The hooks section specifies webhook endpoints that Aperture calls when conditions match. A unique string key identifies each hook, and grants reference this key. For step-by-step setup, refer to [build a custom webhook][docs-aperture-build-custom-webhook]. For integration-specific guides, refer to [integrate Oso with Aperture][docs-aperture-integrate-oso] or [integrate Cerbos with Aperture][docs-aperture-integrate-cerbos].

The following example shows the hooks configuration:

```json
{
  "hooks": {
    "oso": {
      "url": "https://api.osohq.com/api/agents/v1/model-request",
      "apikey": "<oso-api-key>",
      "timeout": "10s"
    },
    "my-webhook": {
      "url": "https://example.com/webhook",
      "apikey": "<api-key>"
    }
  }
}
```

Each hook configuration accepts the following fields:

## hooks (cont. 1)

| Field            | Type    | Required | Default       | Description                                                                                                                                                                                                                                     |
| ---------------- | ------- | -------- | ------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| url            | string  | Yes      | N/A           | HTTP or HTTPS endpoint to POST hook data to.                                                                                                                                                                                                  |
| apikey         | string  | No       | ""          | API key that Aperture sends to the hook endpoint using the method specified by authorization.                                                                                                                                                 |
| authorization  | string  | No       | "bearer"    | How Aperture sends the API key. Supports the same values as provider authorization: bearer, x-api-key, x-goog-api-key, hec, cf-aig-authorization.                                                                                     |
| timeout        | string  | No       | "5s"        | Maximum duration to wait for the hook to respond.                                                                                                                                                                                               |
