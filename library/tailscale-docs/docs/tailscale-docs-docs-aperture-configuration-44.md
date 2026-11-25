---
title: "Aperture configuration reference: Validation (cont. 6)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Validation (cont. 6)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-43.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-45.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Validation (cont. 6).

## Validation (cont. 6)

| Condition                                                                              | Message                                                                                                                                                                  | Severity |
| -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------- |
| Invalid connector ID                                                                   | connectors.servers.{id}: invalid ID "{id}"; connector IDs must match [a-zA-Z][a-zA-Z0-9]* (letters and digits only, starting with a letter; no hyphens or underscores) | Error    |
| Connector missing URL                                                                  | connectors.servers.{id}: URL is required                                                                                                                               | Warning  |
| Connector auth validation failure                                                      | connectors.servers.{id}.auth: {details}                                                                                                                                | Error    |
| Invalid connector label                                                                | connectors.servers.{id}.labels: invalid label "{label}"; labels must match [a-zA-Z0-9][a-zA-Z0-9._-]* (no slashes)                                                     | Error    |
| Reserved label on a user connector                                                     | connectors.servers.{id}.labels: removed reserved label "system"                                                                                                        | Warning  |

## Validation (cont. 7)

| Condition                                                                              | Message                                                                                                                                                                  | Severity |
| -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------- |
| Duplicate connector ID across mcp and connectors                                   | config: server ID "{id}" is defined in both 'mcp.servers' and 'connectors.servers'; IDs must be unique across both sections                                            | Error    |
| Hook                                                                               |                                                                                                                                                                          |          |
| Hook missing URL                                                                       | hook {name} has no url configured                                                                                                                                      | Warning  |
| Hook invalid URL scheme                                                                | hook {name} has invalid URL scheme (must be http:// or https://): {url}                                                                                                | Warning  |
| Hook invalid authorization type                                                        | hook {name} has invalid authorization type: {type}                                                                                                                     | Warning  |
