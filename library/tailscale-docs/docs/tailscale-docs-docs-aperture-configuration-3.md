---
title: "Aperture configuration reference: Configuration reference (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Configuration reference (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-4.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Configuration reference (cont. 1).

## Configuration reference (cont. 1)

| Section                   | Required | Description                                                                                                                                                                                                                                                                                                            |
| ------------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| quotas                  | No       | Dollar-based spending limits using token buckets.                                                                                                                                                                                                                                                                      |
| hooks                   | No       | Webhook endpoint configurations.                                                                                                                                                                                                                                                                                       |
| exporters               | No       | LLM session log export configuration. Supports S3-compatible storage.                                                                                                                                                                                                                                                  |

## Configuration reference (cont. 2)

| Section                   | Required | Description                                                                                                                                                                                                                                                                                                            |
| ------------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| database                | No       | Data storage settings, including capture retention policies.                                                                                                                                                                                                                                                           |
| connectors              | No       | Outbound integrations (MCP servers and HTTP APIs) with authentication.                                                                                                                                                                                                                                                 |
| auto_cost_basis         | No       | Boolean (default true). When true and no explicit cost_basis is set, Aperture recognizes OpenRouter and Vercel AI Gateway from the provider baseurl, then falls back to the provider's compatibility flags. Set to false to disable inferred token-rate estimates. Provider-supplied costs remain available. |
