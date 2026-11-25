---
title: "Aperture configuration reference: providers (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: providers (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-6.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: providers (cont. 1).

## providers (cont. 1)

| Field            | Type   | Required | Default                                    | Description                                                                                                                                                                                                                               |
| ---------------- | ------ | -------- | ------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| baseurl        | string | Yes      | N/A                                        | Base URL for the provider's API.                                                                                                                                                                                                          |
| models         | array  | Yes      | []                                       | List of model IDs available from this provider. A provider with no models cannot serve requests.                                                                                                                                          |
| apikey         | string | No       | ""                                       | API key for authentication.                                                                                                                                                                                                               |
| authorization  | string | No       | "bearer"                                 | Authorization header type.                                                                                                                                                                                                                |

## providers (cont. 2)

| Field            | Type   | Required | Default                                    | Description                                                                                                                                                                                                                               |
| ---------------- | ------ | -------- | ------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| auth_mode      | string | No       | "" (override)                            | Source of the upstream credential. One of ""/override (inject the configured apikey), passthrough (forward the client's credential, fall back to apikey), or none (send no credential). Refer to [auth_mode][ar-auth-mode]. |
| name           | string | No       | ""                                       | Display name for the UI.                                                                                                                                                                                                                  |
| description    | string | No       | ""                                       | Description shown in the UI.                                                                                                                                                                                                              |
| compatibility  | object | No       | openai_chat enabled, all others disabled | API compatibility flags. Refer to [compatibility flags][docs-provider-flags] for details.                                                                                                                                                 |
