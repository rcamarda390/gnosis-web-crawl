---
title: "Connection types: Using tailscale ping"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/connection-types.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connection types: Using tailscale ping."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-connection-types.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-connection-types-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-connection-types-4.md
---

# Connection types

> Source: https://tailscale.com/docs/reference/connection-types.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connection types: Using tailscale ping.

## Using tailscale ping

You can also use [tailscale ping][docs-cli-ping] to determine if you can establish a direct connection from your current device to another device in the tailnet.

#### Direct connection example

The following output shows an example of your-device connected directly to another-device:

```
> user@your-device:~$ tailscale ping another-device
pong from another-device (100.113.160.82) via DERP(nyc) in 130ms
pong from another-device (100.113.160.82) via DERP(nyc) in 37ms
pong from another-device (100.113.160.82) via DERP(nyc) in 50ms
pong from another-device (100.113.160.82) via DERP(nyc) in 38ms
pong from another-device (100.113.160.82) via 140.82.13.138:41641 in 35ms
```

Here, the first few packets go through the nearest DERP server while Tailscale negotiates a direct connection. After the direct connection is established, subsequent packets go directly to the destination.

#### Peer relayed connection example

The following output shows an example of your-device connected to another-device using a peer relay server:

```
> user@your-device:~$ tailscale ping another-device
pong from another-device (100.97.143.93) via DERP(lax) in 40ms
pong from another-device (100.97.143.93) via peer-relay(192.168.64.2:7777:vni:1) in 4ms
pong from another-device (100.97.143.93) via peer-relay(192.168.64.2:7777:vni:1) in 5ms
pong from another-device (100.97.143.93) via peer-relay(192.168.64.2:7777:vni:1) in 3ms
pong from another-device (100.97.143.93) via peer-relay(192.168.64.2:7777:vni:1) in 4ms
pong from another-device (100.97.143.93) via peer-relay(192.168.64.2:7777:vni:1) in 5ms
pong from another-device (100.97.143.93) via peer-relay(192.168.64.2:7777:vni:1) in 4ms
pong from another-device (100.97.143.93) via peer-relay(192.168.64.2:7777:vni:1) in 4ms
pong from another-device (100.97.143.93) via peer-relay(192.168.64.2:7777:vni:1) in 4ms
pong from another-device (100.97.143.93) via peer-relay(192.168.64.2:7777:vni:1) in 3ms
direct connection not established
```

## Using tailscale ping (cont. 1)

#### DERP relayed connection example

The following output shows an example of your-device connected to another-device using a DERP server as a relay:

```
> user@your-device:~$ tailscale ping another-device
pong from another-device (100.104.93.78) via DERP(tor) in 53ms
pong from another-device (100.104.93.78) via DERP(tor) in 196ms
pong from another-device (100.104.93.78) via DERP(tor) in 50ms
pong from another-device (100.104.93.78) via DERP(tor) in 214ms
pong from another-device (100.104.93.78) via DERP(tor) in 273ms
pong from another-device (100.104.93.78) via DERP(tor) in 274ms
pong from another-device (100.104.93.78) via DERP(tor) in 282ms
pong from another-device (100.104.93.78) via DERP(tor) in 273ms
pong from another-device (100.104.93.78) via DERP(tor) in 76ms
pong from another-device (100.104.93.78) via DERP(tor) in 152ms
direct connection not established
```

## Why Tailscale can't always use direct connections

Tailscale can't always establish a direct connection between devices. And if network conditions change, it's possible for an existing direct connection to fall back to a relayed connection if a direct connection is no longer possible. The most common scenarios that prevent direct connections include blocked UDP packets and hard NAT scenarios.

## Blocked UDP packets

To establish a direct connection, a device must be able to send and receive UDP packets. If something on the network blocks direct UDP connections, devices can't establish direct connections, but they can still use relayed connections using a [Tailscale Peer Relay server][docs-peer-relays] or a DERP server.

In these cases, to prevent relayed connections, work with your network or service provider to allow outbound and return UDP traffic.
