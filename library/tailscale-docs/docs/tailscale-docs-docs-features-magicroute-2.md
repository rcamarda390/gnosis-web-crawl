---
title: "MagicRoute: Limitations"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/magicroute.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use MagicRoute: Limitations."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-magicroute.md
---

# MagicRoute

> Source: https://tailscale.com/docs/features/magicroute.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MagicRoute: Limitations.

## Limitations

MagicRoute does not guarantee equal traffic volume, capacity-based balancing, or selection of the geographically closest or fastest connector or Service host. For route eligibility, longest-prefix matching, and the absence of cross-prefix failover, refer to [Route selection][docs-route-selection-prefix-matching].

To report a problem with the beta, [contact Tailscale Support][co-support].

[co-support]: /contact/support

[docs-custom-derp]: /docs/reference/derp-servers/custom-derp-servers

[docs-ha]: /docs/how-to/set-up-high-availability

[docs-multi-cluster-ingress]: /docs/kubernetes-operator/ingress/multi-cluster

[docs-recommended-exit-nodes]: /docs/features/exit-nodes/auto-exit-nodes

[docs-route-selection-configure]: /docs/features/route-selection#change-the-route-selection-option

[docs-route-selection-prefix-matching]: /docs/features/route-selection#route-eligibility-and-prefix-matching

[docs-route-selection-use-cases]: /docs/features/route-selection#route-selection-use-cases

[docs-route-selection-verify]: /docs/features/route-selection#verify-route-selection

[docs-route-selection]: /docs/features/route-selection

[docs-tailscale-services]: /docs/features/tailscale-services
