---
title: "\"Zero Trust Networking\" definition: Shameless plug"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/zero-trust.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use \"Zero Trust Networking\" definition: Shameless plug."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-zero-trust.md
---

# "Zero Trust Networking" definition

> Source: https://tailscale.com/docs/concepts/zero-trust.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use "Zero Trust Networking" definition: Shameless plug.

## Shameless plug

Naturally, we recommend gradually deploying Tailscale as part of each step.

* Tailscale is available as a native client app for your users' devices
  running Windows, macOS, iOS, Android, and Linux.

* Tailscale supports a mesh of [subnet routers][docs-subnets] using any
  combination of IPv4 and [IPv6][docs-ipv6]. It minimizes latency by
  forming a mesh between all subnets, rather than routing through a central
  choke point.

* Tailscale supports a hybrid configuration of Zero Trust and subnet routes,
  making it easier to migrate huge networks cautiously and incrementally.

* Tailscale integrates with your [corporate SSO][docs-sso-providers] and
  handles all issues with login, key distribution, [key rotation][bl-rotate-ssh-keys], packet
  filtering, and [access control][docs-access-control].

You can read more in [How Tailscale Works][bl-how-tailscale-works].

[bl-how-tailscale-works]: /blog/how-tailscale-works

[bl-rotate-ssh-keys]: /blog/rotate-ssh-keys

[docs-access-control]: /docs/features/access-control

[docs-ipv6]: /docs/concepts/ipv6

[docs-sso-providers]: /docs/integrations/identity

[docs-subnets]: /docs/features/subnet-routers

[xt-google-beyond-corp]: https://research.google/pubs/pub43231

[xt-wapo-nsa]: https://www.washingtonpost.com/world/national-security/nsa-infiltrates-links-to-yahoo-google-data-centers-worldwide-snowden-documents-say/2013/10/30/e51d661e-4166-11e3-8b74-d89d714ca4dd_story.html
