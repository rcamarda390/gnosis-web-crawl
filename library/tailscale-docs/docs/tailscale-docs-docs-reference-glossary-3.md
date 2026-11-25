---
title: "Terminology and concepts: Tailscale IP address"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/glossary.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Terminology and concepts: Tailscale IP address."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-glossary.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-glossary-2.md
---

# Terminology and concepts

> Source: https://tailscale.com/docs/reference/glossary.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminology and concepts: Tailscale IP address.

## Tailscale IP address

A [Tailscale IP address][ar-tailscale-ip-address] is a [unique IP address][docs-ip-and-dns-addresses] assigned to each device in your Tailscale network. It's always in the form 100.x.y.z (for example, 100.100.123.123). It stays the same even when switching between your home internet connection, cellular networks, or coffee shop Wi-Fi networks.

## Tunnel

In networking, a tunnel is an encapsulated connection between one or more points in a network. It lets users, devices, or resources communicate securely over a public data network.

## Underlay network

An underlay network is the physical or existing IP network over which Tailscale runs, such as your home Wi-Fi, office LAN, or your cloud or data center's internet connection. Tailscale uses this underlay for actual packet transport, creating an [overlay network][ar-overlay-network] on top of the underlay that handles encryption, NAT traversal, access controls, and many more features.

## WireGuard

[WireGuard][xt-wireguard] is the underlying cryptographic protocol that Tailscale uses.

[ar-device]: #device

[ar-full-tunnel]: #full-tunnel

[ar-identity-provider]: #identity-provider

[ar-nat-traversal]: #nat-traversal

[ar-node]: #node

[ar-overlay-network]: #overlay-network

[ar-tailnet-policy-file]: #tailnet-policy-file

[ar-tailnet]: #tailnet

[ar-tailscale-ip-address]: #tailscale-ip-address

[ar-split-tunnel]: #split-tunnel

[ar-underlay-network]: #underlay-network

[ar-wireguard]: #wireguard

[bl-how-nat-traversal-works]: /blog/how-nat-traversal-works

[bl-how-tailscale-control-plane]: /blog/how-tailscale-works#the-control-plane-key-exchange-and-coordination

[bl-how-tailscale-mesh-networks]: /blog/how-tailscale-works#mesh-networks

[bl-tailscale-how-hub-spoke]: /blog/how-tailscale-works#hub-and-spoke-networks

[co-api]: /api

[co-open-source]: /opensource

[docs-acls]: /docs/features/access-control/acls

[docs-app-connectors]: /docs/features/app-connectors/how-to/setup

[docs-cli]: /docs/reference/tailscale-cli

[docs-control-plane]: /docs/concepts/control-data-planes#control-plane

[docs-coordination-server]: /docs/concepts/control-data-planes#coordination-server

[docs-data-plane]: /docs/concepts/control-data-planes#data-plane

[docs-derp-servers]: /docs/reference/derp-servers

[docs-encryption]: /docs/concepts/tailscale-encryption

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-ip-and-dns-addresses]: /docs/concepts/ip-and-dns-addresses

[docs-magicdns]: /docs/features/magicdns

[docs-policy-syntax]: /docs/reference/syntax/policy-file

[docs-sso-providers]: /docs/integrations/identity

[docs-subnets]: /docs/features/subnet-routers

[docs-tags]: /docs/features/tags

[docs-tailnet]: /docs/concepts/tailnet

[xt-gh-tailscale-hujson]: https://github.com/tailscale/hujson

[xt-wikipedia-nat]: https://en.wikipedia.org/wiki/Network_address_translation

[xt-wireguard]: https://www.wireguard.com
