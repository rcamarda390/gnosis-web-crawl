---
title: "Aperture configuration reference: providers (cont. 3)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: providers (cont. 3)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-5.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-7.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: providers (cont. 3).

## providers (cont. 3)

| Field            | Type   | Required | Default                                    | Description                                                                                                                                                                                                                               |
| ---------------- | ------ | -------- | ------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| cost_basis     | string | No       | Auto-inferred                              | Override the pricing service used for cost estimation. Refer to [cost basis][docs-aperture-provider-compatibility-cost-basis] in the provider configuration reference for valid values.                                                   |
| preference     | int    | No       | 0                                        | Routing priority when a model is available from multiple providers. Higher value wins.                                                                                                                                                    |
| disabled       | bool   | No       | false                                    | Deactivates the provider without removing its configuration. Disabled providers are excluded from routing and /v1/models.                                                                                                               |
| add_headers    | array  | No       | []                                       | Custom headers added to every upstream request for this provider. Each entry uses "Header-Name: value" format. Aperture redacts the values of these headers in stored captures and S3 exports.                                          |

## providers (cont. 4)

| Field            | Type   | Required | Default                                    | Description                                                                                                                                                                                                                               |
| ---------------- | ------ | -------- | ------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| model_cost_map | array  | No       | []                                       | Map unknown model names to known models for pricing. Refer to [model cost map][docs-aperture-provider-compatibility-model-cost-map].                                                                                                      |

\[Missing snippet: aperture\_provider\_auth\_note.mdx]

#### auth_mode

The auth_mode field controls how Aperture obtains the credential it sends to the upstream provider. It does not affect routing, model selection, or the authorization header format. Use authorization to configure that format. Valid auth_mode values are:
