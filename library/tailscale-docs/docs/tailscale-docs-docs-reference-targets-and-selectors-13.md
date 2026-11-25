---
title: "Targets and selectors: Wildcard selectors (cont. 4)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/targets-and-selectors.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Targets and selectors: Wildcard selectors (cont. 4)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-12.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-14.md
---

# Targets and selectors

> Source: https://tailscale.com/docs/reference/targets-and-selectors.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Targets and selectors: Wildcard selectors (cont. 4).

## Wildcard selectors (cont. 4)

| Feature                                                                                    | Context                               | Wildcard behavior                                                                                                                                                                                                                                                                                                                                                                  |
| ------------------------------------------------------------------------------------------ | ------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tailscale SSH                                                                              | The acceptEnv field                 | Can contain the * and ? wildcard selectors. * matches zero or more characters. ? matches a single character.                                                                                                                                                                                                                                                               |

## Wildcard selectors (cont. 5)

| Feature                                                                                    | Context                               | Wildcard behavior                                                                                                                                                                                                                                                                                                                                                                  |
| ------------------------------------------------------------------------------------------ | ------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| General tests                                                                              | The src, accept, or deny fields | Wildcard selectors are not allowed. They must refer to specific entities. For example, you can't use tags:* as the destination in an accept rule.                                                                                                                                                                                                                              |

> Note:
>
> App connectors and wildcards You can use wildcard selectors in app connector domain configurations (such as *.example.com), but the behavior is non-inclusive of the parent domain.
