---
title: "Subnet routers: Route DNS lookups to an internal DNS server"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/subnet-routers.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Subnet routers: Route DNS lookups to an internal DNS server."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-subnet-routers.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-subnet-routers-5.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-subnet-routers-7.md
---

# Subnet routers

> Source: https://tailscale.com/docs/features/subnet-routers.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Subnet routers: Route DNS lookups to an internal DNS server.

## Route DNS lookups to an internal DNS server

DNS configuration lets your tailnet resolve names both for Tailscale devices and for resources on the advertised subnets. This capability enables seamless name resolution across your hybrid network environment.

You can add [Tailscale IP addresses to public DNS records][docs-dns] because Tailscale IP addresses are only accessible to authenticated users of your network. You can use an internal DNS server on your subnet by configuring split DNS in the [DNS](https://console.tailscale.com/admin/dns) page of the admin console.

## Set up high availability

For critical environments, redundant subnet routers provide reliability by ensuring continued connectivity even if individual subnet router devices fail. This approach is essential for production networks where continuous availability is required.

You can set up high availability to ensure your network is connectable even if one subnet router goes offline. For more information, refer to our topic on [high availability failover][docs-high-availability].

> Warning:
>
> When setting up subnet routers for high availability (HA), be careful with the --accept-routes flag. This applies to active-passive failover when routers advertise the same routes, and to regional routing with in-region failover when they do so in the same region. If you enable --accept-routes on those routers, a standby router can accept its own advertised routes from the primary router.
>
> This leads to an inefficient routing path. If both subnet routers advertise and accept 192.168.1.0/24, the standby router will send all 192.168.1.0/24 traffic through the primary router, even though it is directly connected to that network.
>
> For most HA subnet router setups, use the --advertise-routes flag alone. Avoid using --accept-routes unless you specifically need that routing behavior.

## Use overlapping routes with different prefix lengths

Tailscale supports advertising overlapping subnet routes with different prefix lengths from multiple subnet routers. When traffic is sent to a destination IP address, Tailscale uses longest prefix matching (LPM) to select the most specific route available.

For example, if you configure:

* Subnet router A advertising 10.0.0.0/16
* Subnet router B advertising 10.0.0.0/24

Traffic is routed based on the most specific match:

* 10.0.0.1 routes through subnet router B (matched by the more specific /24 route)
* 10.0.1.1 routes through subnet router A (only matched by the /16 route)

This capability is useful for scenarios where you need granular control over routing within a larger address space, such as:

* Directing specific subnets through dedicated routers for performance
* Applying different security policies to specific subnets
* Gradually migrating subnets to new infrastructure

> Warning:
>
> Tailscale does not fall back to a less-specific route when the subnet router for a more-specific route goes offline. In the example above, if subnet router B (advertising 10.0.0.0/24) becomes unavailable, Tailscale drops traffic to 10.0.0.1 rather than falling back to subnet router A's 10.0.0.0/16 route.
>
> Tailscale treats each advertised prefix independently using static route selection, not dynamic routing. An offline router cannot withdraw its route advertisement, so clients continue to prefer the more-specific prefix even when no healthy router serves it.
>
> To avoid this, configure all subnet routers that advertise a broader prefix to also advertise the more-specific prefix. For example, have subnet router A advertise both 10.0.0.0/16 and 10.0.0.0/24. This ensures the more-specific prefix has multiple candidate routers and can fail over if one goes offline.
>
> For more information about this behavior and additional workarounds, refer to [overlapping subnet route failover][docs-troubleshooting-overlapping-route-failover].
