---
title: "Is my traffic routed through your servers?"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/traffic-routing-through-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Is my traffic routed through your servers?."
relates_to:
---

# Is my traffic routed through your servers?

> Source: https://tailscale.com/docs/concepts/traffic-routing-through-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Is my traffic routed through your servers?.

Last validated Jan 5, 2026

No.

Tailscale routes traffic over the shortest path possible. In most cases,
this is a direct, peer-to-peer connection.

In cases where a direct connection cannot be established, devices will
communicate by bouncing traffic off of one or more geographically
[distributed relay servers][bl-how-tailscale-derp], called DERPs. The traffic that bounces
through our relay servers is encrypted and no different security-wise than
the other dozen hops your internet packets already make when passing over
the network from point A to B.

[bl-how-tailscale-derp]: /blog/how-tailscale-works#encrypted-tcp-relays-derp
