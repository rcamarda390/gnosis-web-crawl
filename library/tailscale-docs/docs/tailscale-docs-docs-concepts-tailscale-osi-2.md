---
title: "Tailscale and the OSI model: Tailscale and the OSI model (continued 2)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailscale-osi.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale and the OSI model: Tailscale and the OSI model (continued 2)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-osi.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-osi-3.md
---

# Tailscale and the OSI model

> Source: https://tailscale.com/docs/concepts/tailscale-osi.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale and the OSI model: Tailscale and the OSI model (continued 2).

## Tailscale and the OSI model (continued 2)

| #  | Layer                                   | Description                                                                                                                                                                                                                                                            |
| :- | :------------------------------------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 3  | [Network layer][ar-network-layer]           | The network layer handles routing packets and managing IP addresses (IPv4 and IPv6) to facilitate data transmission between networks.                                                                                                                                      |
| 2  | [Data link layer][ar-data-link-layer]       | The data link layer manages data encapsulation (called framing), data transfer between two directly connected devices, and error detection and correction. It involves two main sub-layers: the logical link control (LLC) layer and the media access control (MAC) layer. |
| 1  | [Physical layer][ar-physical-layer]         | The physical layer involves the physical connection between devices, including cables, switches, and other network interface cards (NICs).                                                                                                                                 |

While the OSI model is a valuable tool for understanding and discussing network architectures, it rarely perfectly aligns with real-world implementations, especially when considering modern networking technologies like Tailscale.

## Tailscale and the OSI model (continued 3)

Tailscale is primarily a network layer solution providing direct support for specific applications and a generic network layer that other applications can use. It achieves this functionality by leveraging [WireGuard][docs-wireguard], a modern virtual private network (VPN) protocol known for its efficiency and simplicity.

Tailscale leverages the WireGuard protocol, which begins at the network layer. But because it's a virtual interface that abstracts the data link and physical layers, it can be thought of as using a virtual instance of the complete OSI model, from physical to application. This abstraction creates a situation where network layers operate within other network layers. Consequently, there's ambiguity around categorizing the physical and data link layers in the context of WireGuard and Tailscale.

A significant implication of Tailscale and WireGuard operating primarily at the network layer (rather than the data link layer) is that certain network operations might behave differently than on a traditional local area network (LAN), such as broadcasting or multicasting to other devices. As a result, some protocols designed for LAN environments might behave unexpectedly when used over a Tailscale network (known as a [tailnet][docs-tailnet]).

While the OSI model provides a valuable framework for discussing network technologies like Tailscale and WireGuard, it's essential to recognize its limitations and how these modern solutions can deviate from or complicate the traditional model. Understanding these nuances is crucial to understand when implementing, designing, or [troubleshooting][docs-device-connectivity] systems that operate over a tailnet.

The following sections provide information about how Tailscale and its underlying technologies relate to the layers of the OSI model.
