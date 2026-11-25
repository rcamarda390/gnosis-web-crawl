---
title: "DERP servers"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/derp-servers.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use DERP servers."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-derp-servers-2.md
---

# DERP servers

> Source: https://tailscale.com/docs/reference/derp-servers.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DERP servers.

Last validated Jan 21, 2026

[DERP (Designated Encrypted Relay for Packets) servers][bl-how-tailscale-derp] manage device connections and [NAT traversal][bl-how-nat-traversal-works]. They serve two primary purposes:

1. Negotiating and establishing connections between tailnet devices (direct or relayed).
2. Serving as a fallback option [when a direct connection isn't possible][docs-device-connectivity] and a [peer relay server][docs-peer-relays] isn't available.

Most connections between tailnet devices only use DERP servers to establish a direct connection to another tailnet device. But as a last resort, when other connection types aren't possible due to hard NAT, firewalls, or another reason, devices can communicate using a DERP server as a relay. DERP servers are dual-stack, meaning they support IPv4 and [IPv6][docs-ipv6]. As a result, they can facilitate connections between IPv4-only and IPv6-only devices.

## Relayed connections using DERP servers

DERP relayed connections are one of two types of relayed connections in Tailscale. The other type is [peer relay connections][docs-peer-relays]. Peer relay connections use other devices in your Tailscale network (known as a tailnet) to relay traffic instead of DERP servers.

When a [direct connection][docs-connection-types] isn't possible Tailscale first attempts to use any available peer relays in the tailnet. If there aren't any peer relays available, it then falls back to DERP servers. You must set up peer relays to use them; refer to [Tailscale Peer Relays][docs-peer-relays] for more information.

Tailscale [encrypts][docs-encryption] all data sent between devices using a DERP relayed connection using [WireGuard][docs-wireguard]. Because Tailscale private keys never leave the local device that generated them, it's impossible for a DERP server to decrypt your traffic. A DERP server blindly forwards already-encrypted traffic from one device to another.

## DERP server locations

Tailscale has DERP servers across multiple geographic regions to facilitate [high availability][docs-high-availability] and low latency. Most regions have at least three DERP servers.

Each Tailscale client receives a [DERP map][co-derp-map] from the Tailscale [coordination server][docs-control-data-planes]. This map describes all the DERP servers available to the client. The client selects a *home DERP server* based on latency information and reports its selection to the coordination server. The coordination server then shares each client's selection with the other clients across the tailnet.

Tailscale runs DERP servers in the following locations:

* Australia (Sydney)
* Brazil (São Paulo)
* Canada (Toronto)
* Finland (Helsinki)
* France (Paris)
* Germany (Frankfurt, Nuremberg)
* Hong Kong (Hong Kong)
* India (Mumbai)
* Japan (Tokyo)
* Kenya (Nairobi)
* Netherlands (Amsterdam)
* Poland (Warsaw)
* Singapore (Singapore)
* South Africa (Johannesburg)
* Spain (Madrid)
* United Arab Emirates (Dubai)
* United Kingdom (London)
* United States (Ashburn, Chicago, Dallas, Denver, Honolulu, Los Angeles, Miami, New York City, San Francisco, and Seattle)

Tailscale clients automatically select the nearest relay for low latency. Tailscale is continually expanding and adding more DERP servers as needed to provide low-latency connections.

With clients that support the [Tailscale CLI][docs-cli], you can use the [tailscale netcheck][docs-cli-netcheck] command to get a list of the DERP servers applicable to your Tailscale device.
