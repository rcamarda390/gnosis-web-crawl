---
title: "Aperture configuration reference: database (cont. 3)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: database (cont. 3)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-32.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-34.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: database (cont. 3).

## database (cont. 3)

| Field                  | Type    | Default | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ---------------------- | ------- | ------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| retention            | object  | {}    | Capture data retention policy. Refer to the following retention fields.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

## database (cont. 4)

| Field                  | Type    | Default | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ---------------------- | ------- | ------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| headers              | object  | {}    | Header filtering policy. Controls which request and response headers are stored in a queryable form and can be used as filters on supported Aperture admin dashboard pages. Empty (the default) disables the feature. Refer to the following header fields.                                                                                                                                                                                                                                                                                                           |

#### database.retention fields
