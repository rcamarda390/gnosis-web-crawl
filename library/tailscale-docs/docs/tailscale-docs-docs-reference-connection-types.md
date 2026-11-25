---
title: "Connection types"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/connection-types.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connection types."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-connection-types-2.md
---

# Connection types

> Source: https://tailscale.com/docs/reference/connection-types.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connection types.

Last validated Jun 1, 2026

Tailscale [connects devices][docs-connect-to-devices] within a Tailscale network (known as a [tailnet][docs-tailnet]) using three connection types:

* Direct connections: Devices send packets directly to each other using UDP.
* DERP relayed connections: Devices send packets through [DERP servers][docs-derp-servers].
* Tailscale Peer Relay connections: Devices send packets through another device in the same tailnet acting as a relay.

All three options are end-to-end [encrypted][docs-encryption] with [WireGuard][docs-wireguard]. The primary difference between them is performance, not security. Direct connections usually provide the lowest latency and highest throughput, while relayed connections are a fallback when direct connectivity isn't possible.

## How Tailscale establishes connections

In a typical scenario, two devices in a tailnet follow a standard sequence when negotiating a [connection between them][docs-device-connectivity].

The following example scenario shows this sequence of events between two devices connected to the same tailnet, named device-a and device-b. Because both devices are connected to the tailnet, they each have a connection to the closest DERP server to help them negotiate and establish connections to other tailnet devices.

1. device-a starts a connection to device-b.
2. device-a connects to the DERP server that device-b is already using.
3. device-a sends the connection request to device-b through a DERP server.
4. Devices exchange direct-connection details using their connected DERP servers.
   1. device-a sends a request for direct connection details.
   2. device-b responds with its direct connection details.
5. Both devices perform NAT traversal. They try various NAT traversal strategies to establish a direct UDP tunnel between themselves.
   1. If NAT traversal succeeds, device-a and device-b establish a direct (peer-to-peer) connection. They don't need to relay packets through a third device (such as a DERP server or a peer relay server).
   2. If the devices can't establish a direct connection, they try to connect using a Tailscale Peer Relay server. For this to be possible, the tailnet must have at least one peer relay device that both device-a and device-b can access.
   3. If there's no available peer relay, the devices remain connected using the DERP server to relay packets between them.
6. Tailscale periodically re-checks if it can establish a direct connection or a peer relay connection.

All connections start as relayed through a DERP server, and Tailscale then tries to upgrade them to a direct connection. If that fails, Tailscale tries to connect them using a peer relay. If that fails, the connection remains relayed through the DERP server.

## Direct connections

A direct connection is a peer-to-peer connection between two tailnet devices where they can send packets directly to each other over UDP. In most cases, a direct connection is preferable to a relayed connection because it offers higher throughput and lower latency.

Tailscale's ability to establish a direct connection depends on its [NAT traversal logic][bl-how-nat-traversal-works] and the network configuration of the devices. In most environments, Tailscale successfully establishes direct connections, but some network configurations (hard NAT) can prevent this and force Tailscale to use relayed connections instead.
