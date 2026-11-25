---
title: "Aperture configuration reference: Validation (cont. 8)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Validation (cont. 8)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-44.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-46.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Validation (cont. 8).

## Validation (cont. 8)

| Condition                                                                              | Message                                                                                                                                                                  | Severity |
| -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------- |
| Exporter                                                                           |                                                                                                                                                                          |          |
| S3 prefix ends with /                                                                | exporters.s3.prefix must not end with a slash                                                                                                                          | Warning  |
| Structural warnings                                                                |                                                                                                                                                                          |          |
| No grants assign admin role                                                            | no grant in grants or temp_grants assigns role:admin; nobody will be able to manage this instance                                                                      | Warning  |
| Providers configured but no grants defined                                             | providers are configured but no grants or temp_grants defined; all access will be denied                                                                               | Warning  |

## Validation (cont. 9)

| Condition                                                                              | Message                                                                                                                                                                  | Severity |
| -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------- |
| Save-only                                                                          |                                                                                                                                                                          |          |
| Empty configuration                                                                    | config must not be empty                                                                                                                                               | Error    |
| Admin lockout prevention                                                               | Rejects saves that would remove the saving user's admin access                                                                                                           | Error    |
| Exporter silent cap                                                                |                                                                                                                                                                          |          |
| S3 exporter limit exceeds 10000                                                      | Aperture silently reduces limit to 10000                                                                                                                             | Silent   |

## Validation (cont. 10)

For model alias validation errors and warnings, refer to [model alias configuration errors][docs-model-alias-errors]. For other common validation issues and how to resolve them, refer to [troubleshooting][docs-aperture-troubleshooting].
