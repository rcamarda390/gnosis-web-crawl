---
title: "Tailscale Peer Relays"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/peer-relay.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Peer Relays."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-peer-relay-2.md
---

# Tailscale Peer Relays

> Source: https://tailscale.com/docs/features/peer-relay.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Peer Relays.

Last validated Feb 4, 2026

Tailscale Peer Relays let you use devices in your Tailscale network (known as a [tailnet][docs-tailnet]) as high-throughput relay servers when [direct connections][docs-connection-types] aren't possible due to network conditions such as [a strict NAT environment][docs-device-connectivity].

Normally, Tailscale relies on its globally distributed [DERP servers][docs-derp-servers] to relay traffic when Tailscale can't establish direct connections between devices. While DERP servers are effective at relaying traffic, they can introduce additional latency, especially for high-throughput applications. When you configure a device as a peer relay, other devices in the same tailnet can use it to relay traffic for client-to-client connections when a direct connection isn't possible. Tailscale first attempts to use any available peer relays in the tailnet before falling back to DERP servers.

> Note:
>
> The following related video provides additional context and examples.

[Peer Relays | Tailscale Explained (video)](https://www.youtube.com/watch?v=wkBSjT1hO6k)

## Use cases

Peer relays are particularly useful in scenarios where you can't establish direct connections between devices due to network restrictions and you require lower latency and higher throughput than what DERP servers can provide. Common use cases include:

* Access restricted infrastructure: Accessing devices behind strict NATs or firewalls where direct connections are not possible, such as in certain corporate or cloud environments.
* File transfers: When transferring large files between devices, peer relays can offer higher throughput, speeding up the transfer process.
* Media streaming: For streaming high-definition video or audio between devices, peer relays can help maintain a smooth streaming experience with less buffering.

> Note:
>
> Peer relays are not intended to replace DERP servers. They complement DERP by providing an additional option for relaying traffic within a tailnet, particularly when you require lower latency and higher throughput. DERP servers still play a crucial role in negotiating connections and providing fallback relay options when peer relays are unavailable.

## How it works

When you configure a device as a peer relay, it listens for incoming relay traffic on a specified UDP port. Other devices in the tailnet can then use this device to relay traffic for client-to-client connections when direct connections aren't possible.

When a device attempts to connect to another device in the tailnet, it first checks if a direct connection is possible. If not, it looks for available peer relays in the tailnet. If a peer relay is available and accessible, the device establishes a connection through the peer relay. If no peer relays are available, the device falls back to using DERP servers to relay the traffic.
