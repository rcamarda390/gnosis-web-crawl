---
title: "Model aliases: Request failures (cont. 3)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/model-aliases.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Model aliases: Request failures (cont. 3)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-10.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-model-aliases-12.md
---

# Model aliases

> Source: https://tailscale.com/docs/aperture/model-aliases.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Model aliases: Request failures (cont. 3).

## Request failures (cont. 3)

| Symptom                            | Diagnostic check                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Client cannot find or select alias | Model aliases do not appear in /v1/models responses or the Aperture chat picker. Use a client that supports entering an explicit model name.                                                                                                                                                                                                                                                                                                                                                                                |

## Request failures (cont. 4)

| Symptom                            | Diagnostic check                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Upstream provider error            | Verify that the upstream provider credentials are valid and have permission to call the resolved model, and that the provider endpoint is healthy.                                                                                                                                                                                                                                                                                                                                                                            |

For general gateway routing, authentication, and logging issues, refer to [Troubleshooting Aperture][docs-troubleshooting].

[ar-give-users-a-task-focused-model-name]: #give-users-a-task-focused-model-name

[ar-keep-a-model-family-on-the-latest-approved-version]: #keep-a-model-family-on-the-latest-approved-version
