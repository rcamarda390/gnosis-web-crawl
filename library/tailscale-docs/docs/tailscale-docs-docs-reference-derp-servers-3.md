---
title: "DERP servers: Availability and downtime"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/derp-servers.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use DERP servers: Availability and downtime."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-derp-servers.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-derp-servers-2.md
---

# DERP servers

> Source: https://tailscale.com/docs/reference/derp-servers.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DERP servers: Availability and downtime.

## Availability and downtime

The Tailscale coordination server maintains a DERP map for each client, and pushes the updated map to each client whenever it changes. Tailscale clients save this list of accessible DERP servers locally. That way, if the [coordination server is down][docs-what-happens-if-the-coordination-server-is-down] but the DERP servers are up, the Tailscale client still has the last known state of DERP servers and can continue to connect to them. This list of DERP servers persists even if the Tailscale client restarts.

In the event of DERP server (or region) outages, the following occurs:

* If a DERP server is added while the coordination server is down, it won't get advertised as an option to Tailscale clients. It will be added the next time the Tailscale client connects to the coordination server.
* If one DERP server in a region becomes unreachable, the Tailscale client selects a different DERP server in the region.
* If the DERP region becomes unreachable, the Tailscale client selects the next closest region.

[bl-how-nat-traversal-works]: /blog/how-nat-traversal-works

[bl-how-tailscale-derp]: /blog/how-tailscale-works#encrypted-tcp-relays-derp

[co-derp-map]: https://controlplane.tailscale.com/derpmap/default

[docs-cli]: /docs/reference/tailscale-cli

[docs-cli-netcheck]: /docs/reference/tailscale-cli#netcheck

[docs-connection-types]: /docs/reference/connection-types

[docs-control-data-planes]: /docs/concepts/control-data-planes

[docs-custom-derp-servers]: /docs/reference/derp-servers/custom-derp-servers

[docs-device-connectivity]: /docs/reference/device-connectivity

[docs-encryption]: /docs/concepts/tailscale-encryption

[docs-high-availability]: /docs/how-to/set-up-high-availability

[docs-ipv6]: /docs/concepts/ipv6

[docs-peer-relays]: /docs/features/peer-relay

[docs-what-happens-if-the-coordination-server-is-down]: /docs/reference/coordination-server-down

[docs-wireguard]: /docs/concepts/wireguard

## Availability and downtime (cont. 1)

[xt-github-derper]: https://github.com/tailscale/tailscale/blob/main/cmd/derper/README.md

[xt-jq]: https://jqlang.github.io/jq/
