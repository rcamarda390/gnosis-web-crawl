---
title: "Device connectivity"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/device-connectivity.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Device connectivity."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-device-connectivity-2.md
---

# Device connectivity

> Source: https://tailscale.com/docs/reference/device-connectivity.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Device connectivity.

Last validated Jan 7, 2026

Devices within a Tailscale network (known as a tailnet) can communicate using one of three [types of connections][docs-types-of-connections]:

* Direct connections
* Relayed connections using [Tailscale Peer Relay servers][docs-peer-relays]
* Relayed connections using [DERP relay servers][docs-derp-relay-servers]

Direct connections provide the best performance because devices connect directly to each other without an intermediary, but a direct connection isn't always possible. When a direct connection isn't possible, Tailscale automatically uses a relayed connection to ensure your devices can connect regardless of the network environment. Peer relay servers are used first if available because they usually offer better performance than DERP servers. If a peer relay isn't available, connections fall back to a DERP relay connection.

The network conditions and network address translation (NAT) types of both sides of a connection determine if Tailscale uses a direct or relayed connection. You can determine the connection type a device is using with the [tailscale status][docs-tailscale-status] command.

## NAT types

NAT is a common method of mapping a private IP address space behind a publicly accessible IP address to deal with the effects of IPv4 address exhaustion. [Tailscale automatically traverses NAT][bl-how-nat-traversal-works] on your behalf to ensure connections between devices aren't hindered by the [complications caused by NAT][xt-rfc-3027-nat-complications].

The NAT configuration of each device in a connection determines whether Tailscale uses a direct or relayed connection. Each device is in one of the following scenarios: [no NAT][ar-no-nat], [easy NAT][ar-easy-nat], or [hard NAT][ar-hard-nat]

> Note:
>
> IPv6 and NAT
>
> NAT is most commonly employed in environments where outbound IPv4 addresses are limited. IPv6 has many more available addresses, so using NAT to preserve public-facing addresses is optional (however, there are [other reasons][xt-rfc-4380-ipv6-nat] to use NAT with IPv6). As a result, devices using IPv6 addresses are considered [easy NAT][ar-easy-nat] because they create direct connections in almost every situation.

## No NAT

In a no NAT scenario, the tailnet device isn't behind a NAT device and has a publicly accessible IP address.

## Easy NAT

Easy NAT describes a less restrictive NAT configuration that makes it easier to access devices behind the NAT device from the internet. Some examples of easy NAT configurations include [full cone NAT][xt-rfc-3489-full-cone-nat], support for port mapping protocols (such as [UPnP][xt-wikipedia-uPNP], [PCP][xt-wikipedia-PCP], or [NAT-PMP][xt-wikipedia-NAT-PMP]), support for [hair pinning][xt-rfc-5128-hairpinning], and consistent port mapping.

## Hard NAT

Hard NAT refers to a restrictive network address translation configuration that prioritizes security but makes it challenging to access devices behind the NAT from the internet. In a hard NAT scenario:

1. The tailnet device has a private address behind a NAT device.
2. When the tailnet device starts a connection, the NAT device employs various protective techniques, which might include:

   * Using complex port allocation strategies.
   * Disabling port mapping protocols (such as [UPnP][xt-wikipedia-uPNP]).
   * Implementing short timeout periods for idle connections.

These measures enhance security but can complicate establishing and maintaining connections, especially for incoming traffic.

This configuration affects how tailnet devices communicate, particularly in complex network environments.

> Note:
>
> Firewalls and NAT
>
> Stateful firewalls that block inbound UDP connections are not NAT. But, if your device has a public IP address but is behind a firewall that blocks inbound UDP connections on the port [tailscaled][docs-tailscaled] listens on, that device operates in the same manner as an easy NAT device.
>
> For more information on how Tailscale handles firewalls, read [How NAT traversal works][bl-how-nat-traversal-works].
