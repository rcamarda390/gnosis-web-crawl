---
title: "Aperture configuration reference: Validation (cont. 4)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Validation (cont. 4)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-42.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-44.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Validation (cont. 4).

## Validation (cont. 4)

| Condition                                                                              | Message                                                                                                                                                                  | Severity |
| -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------- |
| Unknown fields in grant                                                                | Strict JSON parsing error for the unrecognized field                                                                                                                     | Warning  |
| Grant models references undefined provider                                           | models pattern "{pattern}" references provider "{name}" which does not match any declared provider                                                                     | Warning  |
| Grant mcp_tools, mcp_resources, or mcp_templates references undefined MCP server | mcp_tools pattern "{pattern}" references server "{name}" which does not match any declared MCP server                                                                  | Warning  |
| Grant send_hooks references undefined hook                                           | send_hooks references undefined hook "{name}"                                                                                                                          | Warning  |
| Grant quotas references undefined quota                                              | quotas references undefined quota "{name}"                                                                                                                             | Warning  |

## Validation (cont. 5)

| Condition                                                                              | Message                                                                                                                                                                  | Severity |
| -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------- |
| Invalid quota bucket ref template in grant                                             | grants[{n}] grant {n} quotas[{n}]: bucket ref "{ref}" has unsupported template...                                                                                      | Warning  |
| Grant-level add_headers invalid format                                               | add_headers entry "{entry}" must be in "Header-Name: value" format                                                                                                     | Warning  |
| Connector                                                                          |                                                                                                                                                                          |          |
| Connector missing protocol                                                           | connectors.servers.{id}: protocol is required (e.g. "mcp" or "http")                                                                                                   | Error    |
| Unsupported connector protocol                                                         | connectors.servers.{id}: unsupported protocol "{value}" (supported: "mcp", "http")                                                                                     | Error    |
