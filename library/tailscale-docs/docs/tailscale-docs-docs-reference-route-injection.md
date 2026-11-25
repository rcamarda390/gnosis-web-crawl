---
title: "Route injection"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/route-injection.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Route injection."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-route-injection-2.md
---

# Route injection

> Source: https://tailscale.com/docs/reference/route-injection.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route injection.

Last validated Sep 29, 2026

When you set up [subnet routers][docs-subnets], [exit nodes][docs-exit-nodes], or [app connectors][docs-app-connectors], Tailscale injects routes into client routing tables so traffic reaches the correct destination. This topic explains the complete route injection process, including when routes appear in client routing tables, how access controls interact with routing, and how router selection works.

## Route injection and access controls

Routes and access controls operate at different layers and serve different purposes:

* Routes (Layer 3): Determine which IP ranges are reachable through the Tailscale tunnel
* Access controls (ACLs/grants): Determine which connections are permitted over the Tailscale network

A common misconception is that [grants][docs-grants] or [ACLs][docs-acls] control route injection. They do not. Grants control packet filtering, while routes are injected based on what subnet routers advertise and what the control plane approves.

For traffic to flow successfully, you need both:

1. A route to direct packets into the tunnel
2. An access control rule to permit the packets

You can have a route without ACL access (packets enter the tunnel but are dropped by the filter), or ACL access without a route (packets never enter the tunnel). Both conditions must be satisfied for end-to-end connectivity.

## When routes are injected

Routes are injected into a client's routing table when all following conditions are met:

1. A subnet router advertises the route. The subnet router uses --advertise-routes to announce which subnets it can reach.

2. An admin approves the route. Routes must be approved in the [admin console][docs-admin-console-subnets] or through [autoApprovers][docs-policy-syntax-autoapprovers] in the tailnet policy file.

3. The control plane distributes the route. After approval, the control plane includes the route in the network map sent to clients.

4. The client accepts subnet routes. The client must have route acceptance enabled:
   * Windows, macOS, Android, iOS, and tvOS accept routes by default
   * Linux requires [tailscale set --accept-routes][docs-cli-set]

> Note:
>
> Clients receive advertised and approved routes in the network map. They don't ping a subnet router before installing its routes.
>
> If a router is offline or access controls don't permit traffic to flow, the route may still be present but traffic won't successfully traverse it.

## How routes and ACLs interact with CIDR ranges

A common question is whether a grant allowing a CIDR range (like 0.0.0.0/0) causes all advertised routes within that range to be injected. The answer is no. Grants and routes are evaluated independently:

* Route injection: The client receives exactly the routes that subnet routers advertise and admins approve. If a router advertises 10.1.0.0/24, clients get a route to 10.1.0.0/24. A grant allowing 10.0.0.0/8 does not cause additional routes to be injected.

* ACL evaluation: When traffic flows through an injected route, the packet filter checks if a grant permits that specific traffic. A grant allowing 10.0.0.0/8 permits traffic to any IP within that range, regardless of how many or how few routes exist within it.

### Route prefix matching for failover

When multiple subnet routers advertise routes, only *exact* prefix matches are grouped for [high availability][docs-high-availability]. For example:

* Two routers advertising 10.0.0.0/24 are failover candidates for each other
* One router advertising 10.0.0.0/24 and another advertising 10.0.0.0/16 are *not* failover candidates, even though the /16 contains the /24

The operating system's routing table handles longest-prefix matching as usual. If routes exist to both 10.0.0.0/8 and 10.1.0.0/16, traffic to 10.1.0.5 uses the more specific /16 route.
