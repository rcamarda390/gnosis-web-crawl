---
title: "Aperture configuration reference: Validation (cont. 2)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Validation (cont. 2)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-41.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-43.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Validation (cont. 2).

## Validation (cont. 2)

| Condition                                                                              | Message                                                                                                                                                                  | Severity |
| -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------- |
| Invalid quota definition                                                               | quota {name}: {details}                                                                                                                                                | Error    |
| Structural / syntax                                                                |                                                                                                                                                                          |          |
| Duplicate keys in configuration                                                        | duplicate config key "hostname"                                                                                                                                        | Warning  |
| Unknown configuration keys                                                             | unknown config key "basurl"                                                                                                                                            | Warning  |
| Type mismatch in field value                                                           | Field name and json.UnmarshalTypeError details                                                                                                                         | Warning  |

## Validation (cont. 3)

| Condition                                                                              | Message                                                                                                                                                                  | Severity |
| -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------- |
| Provider                                                                           |                                                                                                                                                                          |          |
| Invalid add_headers format                                                           | provider {id}: add_headers entry "Bad-Entry" must be in "Header-Name: value" format                                                                                    | Warning  |
| Quota                                                                              |                                                                                                                                                                          |          |
| Invalid quota name template                                                            | quota "{name}": quota name "{name}" has unsupported template "{template}" after colon                                                                                  | Warning  |
| Grant                                                                              |                                                                                                                                                                          |          |
