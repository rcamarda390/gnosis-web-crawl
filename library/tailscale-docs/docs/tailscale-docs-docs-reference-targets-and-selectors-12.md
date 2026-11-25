---
title: "Targets and selectors: Wildcard selectors (cont. 2)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/targets-and-selectors.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Targets and selectors: Wildcard selectors (cont. 2)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-11.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-13.md
---

# Targets and selectors

> Source: https://tailscale.com/docs/reference/targets-and-selectors.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Targets and selectors: Wildcard selectors (cont. 2).

## Wildcard selectors (cont. 2)

| Feature                                                                                    | Context                               | Wildcard behavior                                                                                                                                                                                                                                                                                                                                                                  |
| ------------------------------------------------------------------------------------------ | ------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Access control policiesIncludes [grants][docs-grants].                                     | The ip field                        | Matches all protocols (TCP, UDP, and ICMP) and ports on the destination.                                                                                                                                                                                                                                                                                                           |

## Wildcard selectors (cont. 3)

| Feature                                                                                    | Context                               | Wildcard behavior                                                                                                                                                                                                                                                                                                                                                                  |
| ------------------------------------------------------------------------------------------ | ------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Synced autogroups                                                                          | Selecting users in a synced autogroup | Wildcard selectors have special considerations. Although the expressions use the wildcard * selector (for example, user:*@example.com), it does not support arbitrary wildcards. For example, user:b*b@example.com will not match bob@example.com.                                                                                                                         |
