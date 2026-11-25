---
title: "Device connectivity: Connectivity matrix"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/device-connectivity.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Device connectivity: Connectivity matrix."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-device-connectivity.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-device-connectivity-3.md
---

# Device connectivity

> Source: https://tailscale.com/docs/reference/device-connectivity.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Device connectivity: Connectivity matrix.

## Connectivity matrix

Both sides of a connection determine if Tailscale uses a direct or relayed connection. The following table shows the possible combinations of NAT types and the expected connection type.

Client A NAT type
Client B NAT type
Expected connection

No NAT
No NAT
Direct

No NAT
Easy NAT
Direct

No NAT
Hard NAT
Direct

Easy NAT
Easy NAT
Direct

Easy NAT
Hard NAT
Relayed

Hard NAT
Hard NAT
Relayed

Tailscale uses a relayed connection if one of the following is true:

* Both devices have a hard NAT configuration.
* One device has a hard NAT configuration and the other has an easy NAT configuration.

By default, relayed connections use a DERP server. However, if you set up a [Tailscale Peer Relay server][docs-peer-relays] in your tailnet, relayed connections use the peer relay first. Peer relays exist as part of your own infrastructure and often offer better performance than DERP servers.

## Troubleshooting with netcheck

If a device uses a relayed connection instead of a direct connection, you can troubleshoot why using the [tailscale netcheck][docs-tailscale-netcheck] command. For step-by-step troubleshooting instructions, refer to [troubleshooting device connectivity][docs-troubleshoot-connectivity].

The tailscale netcheck command returns information about a device's current network connection. The information comes from [STUN][docs-what-is-stun] and the Tailscale client running on the device and can help you troubleshoot connectivity issues. For example, you can use the tailscale netcheck output to troubleshoot why a client might use a DERP relay server instead of a direct connection.

The tailscale netcheck output includes the following fields:

* [UDP][ar-udp]
* [IPv4][ar-ipv4]
* [IPv6][ar-ipv6]
* [Mapping varies by destination IP address][ar-mapping-varies-by-destination-ip-address]
* [Port mapping][ar-port-mapping]

## UDP

The UDP field indicates whether the device can send outbound UDP packets.

| Value | Meaning                                                                  | Interpretation                                                                          |
| --------- | ---------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| True      | The [STUN][docs-what-is-stun] servers have received outbound UDP packets.    | The device has outbound connectivity, which is critical for getting direct connections.     |
| False     | The [STUN][docs-what-is-stun] servers haven't received outbound UDP packets. | The device doesn't have outbound UDP connections and likely isn't using direct connections. |

## IPv4

The IPv4 field shows the device's public IPv4 address and port number.

| Value             | Meaning                                          | Interpretation                                                             |
| --------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------ |
| Yes, <IPv4 address> | The device has a valid IPv4 address and port number. | The device has outbound connectivity, which is crucial for direct connections. |
| No                    | The device doesn't have an IPv4 address.             | If there's no IPv4 address, the device doesn't have network connectivity.      |
