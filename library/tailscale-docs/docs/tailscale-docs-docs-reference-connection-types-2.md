---
title: "Connection types: Relayed connections"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/connection-types.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connection types: Relayed connections."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-connection-types.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-connection-types-3.md
---

# Connection types

> Source: https://tailscale.com/docs/reference/connection-types.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connection types: Relayed connections.

## Relayed connections

A relayed connection is a connection between two devices that is relayed through an intermediate host instead of going directly between the devices. Tailscale uses two kinds of relayed connections:

* DERP relayed connections: Use Tailscale's DERP servers as relays.
* Tailscale Peer relay connections: Use another device in the same tailnet as the relay.

### DERP connections

Tailscale operates a worldwide fleet of [DERP servers][docs-derp-servers]. These servers primarily:

* Help devices discover each other and negotiate connection details.
* Facilitate the transition between connection types (for example, from relayed to direct).
* Provide a fallback connection when a direct connection isn't possible.

Any device that can open an HTTPS connection to an arbitrary host can build a tunnel using DERP relays. DERP servers are reliable but have limited quality of service ([QoS][xt-fortinet-docs-qos]) characteristics, so they are generally slower than direct connections and may offer lower maximum throughput.

Because of this, using a relayed connection when a direct connection would be possible is one of the most common causes of [performance issues][docs-troubleshoot-connectivity].

### Peer relay connections

Peer relay connections use [Tailscale Peer Relays][docs-peer-relays] to relay traffic through another device in the same tailnet when a direct connection between two devices isn't possible.

Peer relay connections are usually faster than DERP connections because they avoid the extra latency of routing traffic through a geographically distant DERP server. However, they still introduce more latency than a fully direct connection, because traffic must pass through an additional hop.

## Determine your connection type

You can determine which connection type you're using by communicating between devices and then inspecting [tailscale status][docs-cli-status] or [tailscale ping][docs-cli-ping].

## Using tailscale status

Run [tailscale status][docs-cli-status] and examine the connection information for the peer device.

* If the output contains "direct", the connection is direct.
* If the output includes "relay", the connection is relayed through a DERP server.
* If the output includes "peer-relay", the connection is relayed through a peer relay device.

The following output shows an example of a direct connection:

```
100.113.160.82 device-a tagged-devices linux active; offers exit node; direct 140.82.13.138:41641
```

The following output shows an example of a relayed connection using a DERP server:

```
100.104.93.78 localhost-0 user@ android active; relay "tor"
```
