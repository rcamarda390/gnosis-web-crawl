---
title: "Aperture configuration reference: Model alias destination validation"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Model alias destination validation."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-45.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-47.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Model alias destination validation.

## Model alias destination validation

For requirements that apply to every destination, including inactive destinations, refer to [model alias destination requirements][docs-model-alias-destination-requirements]. For save-blocking messages, refer to [model alias configuration errors][docs-model-alias-errors].

## Complete example

The following example combines grants, quotas, exporters, providers, hooks, connectors, MCP registration, and database retention in one configuration. Before you save, replace the example credentials and endpoint URLs. Change admin@company.com to your own admin login. Aperture rejects a save that would remove your admin access.
