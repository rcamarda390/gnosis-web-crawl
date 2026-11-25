---
title: "Model aliases: Configuration errors (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/model-aliases.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Model aliases: Configuration errors (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-8.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-10.md
---

# Model aliases

> Source: https://tailscale.com/docs/aperture/model-aliases.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Model aliases: Configuration errors (cont. 1).

## Configuration errors (cont. 1)

| Condition                                                | Error message                                                                                            |
| -------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| Provider not configured or uses reserved ID aperture   | model_aliases.models.{alias}.dst[{index}]: provider "{provider}" is not configured                     |
| Provider is disabled                                     | model_aliases.models.{alias}.dst[{index}]: provider "{provider}" is disabled                           |
| Model not explicitly listed in provider's models array | model_aliases.models.{alias}.dst[{index}]: model "{model}" is not configured for provider "{provider}" |
| Destinations do not share an API compatibility flag      | model_aliases.models.{alias}.dst: destinations do not share any API compatibility: {details}           |

Every destination in a dst array is validated upon save. If an inactive destination violates any condition, Aperture rejects the entire configuration update.

## Request failures

If a request using a model alias fails at runtime, check the following causes:

| Symptom                            | Diagnostic check                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| HTTP 403 Forbidden                 | Verify that the user has an Aperture role grant ({ "role": "user" } or { "role": "admin" }).                                                                                                                                                                                                                                                                                                                                                                                                                              |
