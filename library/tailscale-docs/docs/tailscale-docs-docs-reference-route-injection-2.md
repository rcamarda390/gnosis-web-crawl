---
title: "Route injection: Choosing a router (when multiple routers advertise the same route)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/route-injection.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Route injection: Choosing a router (when multiple routers advertise the same route)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-route-injection.md
---

# Route injection

> Source: https://tailscale.com/docs/reference/route-injection.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route injection: Choosing a router (when multiple routers advertise the same route).

## Choosing a router (when multiple routers advertise the same route)

When multiple subnet routers advertise the same route, Tailscale chooses among eligible subnet routers using the tailnet's [route selection option][docs-route-selection]. The control plane sends the selection to clients in the network map. Clients must accept subnet routes to install them.

Eligible subnet routers must connect to the control plane with a valid, unexpired key. The selection option does not change the exact-prefix requirement for failover or longest-prefix matching.

### Accessible routers for via routing

When using the [via field][docs-via] in grants to specify which routers can handle traffic, only "accessible" routers are candidates. A router is accessible when:

* The router is connected to the control plane
* The router's key has not expired
* Access control rules permit the user to reach the router

via routing is policy-aware: a router must be eligible for the user and traffic in question, and tailnet policy can limit which routers may be used.

If policy prevents a user from using a router, that router won't be a usable via candidate for that user.

## Interaction between routes and grants

Consider this example grant:

```json
{
  "grants": [
    {
      "src": ["group:engineering"],
      "dst": ["192.168.0.0/16"],
      "ip": ["*"]
    }
  ]
}
```

This grant permits group:engineering to send traffic to 192.168.0.0/16. However, the grant does not inject any routes. For traffic to actually reach 192.168.0.0/16:

1. A subnet router must advertise a route covering that range
2. The route must be approved
3. Each client must accept routes

If a subnet router advertises 192.168.1.0/24, clients receive that specific route. Traffic to 192.168.1.50 works (route exists, ACL permits). Traffic to 192.168.2.50 fails because no route covers it, even though the grant would permit the traffic.

Conversely, if a subnet router advertises 10.0.0.0/8 but no grant covers it, clients receive the route but traffic is dropped by the packet filter.

## Troubleshooting

### Routes not appearing on client

If expected routes don't appear on a client:

1. Verify the subnet router is advertising the routes in the admin console or with tailscale status --json on the router.
2. Confirm the routes are approved in the admin console.
3. On Linux, verify route acceptance is enabled. Run tailscale debug prefs and check if RouteAll is true. If false, run tailscale set --accept-routes.
4. Check if a more specific local route takes precedence using your OS routing table commands (ip route on Linux, netstat -rn on macOS).

### Traffic blocked despite route existing

If routes exist but traffic is blocked:

1. Verify an ACL or grant permits the traffic. Run tailscale debug netmap and examine the PacketFilter section to check effective rules.
2. Confirm the destination is reachable from the subnet router itself.
3. Check if firewalls on the subnet router or destination are blocking traffic.

### Failover not working

If failover between subnet routers isn't working:

1. Verify both routers advertise exactly the same routes (same CIDR prefixes).
2. Confirm both routes are approved in the admin console.
3. Check that both routers are connected and have valid keys.

[docs-acls]: /docs/features/access-control/acls

[docs-admin-console-subnets]: /docs/features/subnet-routers#enable-subnet-routes-from-the-admin-console

[docs-app-connectors]: /docs/features/app-connectors

[docs-cli-set]: /docs/reference/tailscale-cli#set

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-grants]: /docs/features/access-control/grants

[docs-high-availability]: /docs/how-to/set-up-high-availability

[docs-policy-syntax-autoapprovers]: /docs/reference/syntax/policy-file#autoapprovers

[docs-route-selection]: /docs/features/route-selection

[docs-subnets]: /docs/features/subnet-routers

[docs-via]: /docs/features/access-control/grants/grants-via
