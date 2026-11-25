---
title: "Tailscale and the OSI model: Application layer"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailscale-osi.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale and the OSI model: Application layer."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-osi.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-osi-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-osi-4.md
---

# Tailscale and the OSI model

> Source: https://tailscale.com/docs/concepts/tailscale-osi.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale and the OSI model: Application layer.

## Application layer

Tailscale provides network services that applications rely on and offers various features that operate at the application layer.

Tailscale features that operate at the application layer include [MagicDNS][docs-magicdns], [Tailscale SSH][docs-tailscale-ssh], [Taildrop][docs-taildrop], [Taildrive][docs-taildrive], the [web interface][docs-web-interface], the [Tailscale CLI][docs-cli], the [Tailscale API][docs-api], [logging and monitoring][docs-log-mesh-traffic], [Tailscale Serve][docs-serve], and [Tailscale Funnel][docs-funnel].

## Presentation layer

The presentation layer handles data encoding, compression, and [encryption][docs-encryption]. Tailscale encrypts packets between tailnet devices using WireGuard and infrastructure packets (such as those to the coordination server). For example, connections using the [disco protocol][xt-disco] for peer-to-peer NAT traversal and relay operations are encrypted. Tailscale also encrypts communication to the control plane using an internal implementation of the [Noise protocol][xt-noise].

## Session layer

At the session layer, Tailscale implements connection tracking and session management for features like subnet routing and NAT traversal using the DERP relay servers.

Tailscale also indirectly influences it by simplifying the connection process between devices, handling automatic peering between tailnet devices, and maintaining persistent connections between devices.

Tailscale features that operate at the session layer include [DERP servers][docs-derp], [subnet routers][docs-subnets], [exit nodes][docs-exit-nodes], [app connectors][docs-app-connectors], [MagicDNS][docs-magicdns], and [NAT traversal][bl-nat-traversal].

## Transport layer

Tailscale employs the WireGuard protocol at the transport layer to establish secure, encrypted tunnels between devices. WireGuard's cryptographic algorithm provides robust encryption, ensuring that data transmitted over the tailnet is secure and maintains its integrity. Tailscale manages the establishment, maintenance, and teardown of these secure connections, providing reliable data transmission even over potentially unreliable networks.

Tailscale features that operate at the transport layer include [DERP servers][docs-derp], [access control][docs-access-control] ([grants][docs-grants] and [ACLs][docs-acls]), [subnet routers][docs-subnets], [exit nodes][docs-exit-nodes], [app connectors][docs-app-connectors], [MagicDNS][docs-magicdns], and [NAT traversal][bl-nat-traversal].

## Network layer

At the network layer, Tailscale handles IP address management and packet routing. Tailscale assigns a unique [Tailscale IP address][docs-tailscale-ip-addresses] to each device in a tailnet and creates a virtual private network (VPN), ensuring that data packets arrive at the correct destination within the tailnet.

Tailscale features that operate at the network layer include packet routing, [IP address assignment][docs-ip-addresses], IPv4 and [IPv6][docs-ipv6] support, [split tunneling][docs-other-vpns], the [coordination server][docs-coordination-server], [access control][docs-access-control] ([grants][docs-grants] and [ACLs][docs-acls]), [subnet routers][docs-subnets], [exit nodes][docs-exit-nodes], and [NAT traversal][bl-nat-traversal].

## Data link layer

When you install the Tailscale client to a device, Tailscale creates a [TUN/TAP][xt-tap-tun] virtual network interface that handles data link layer traffic.

It's important to note that Tailscale intentionally abstracts away most data link layer concerns. Its design focuses on providing network layer connectivity [regardless of the underlying physical or data link layer infrastructure][bl-how-tailscale-works]. This abstraction lets Tailscale provide consistent networking capabilities across a wide range of underlying network infrastructures without directly managing the specifics of the data link layer on each device.
