---
title: "Tailscale identity: How a node gets created"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailscale-identity.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale identity: How a node gets created."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-identity.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-identity-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-identity-4.md
---

# Tailscale identity

> Source: https://tailscale.com/docs/concepts/tailscale-identity.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale identity: How a node gets created.

## How a node gets created

A node's underpinning is based on cryptographic keys, which Tailscale creates by using the [WireGuard®][xt-wireguard] protocol. Once a node is created, the node provides identity for an authenticated entity, the device to which it is tied, and the tailnet to which the node belongs.

When you install the Tailscale client on a device, Tailscale creates a machine public/private key pair. When the Tailscale [control plane][bl-how-tailscale-works-control] needs to interact with a device, it uses the machine key to cryptographically verify the identity of a device. A machine's private key never leaves its device. Tailscale handles machine keys automatically, so users don't need to interact with them.

A node is an authenticated entity (such as a user or a process) that is bound to a specific device, through knowledge of the device's machine private key. The first time an entity uses the Tailscale client to authenticate on a device, Tailscale creates a node public/private key pair on behalf of the authenticated entity. Tailscale validates the device's identity through its machine key, and relies on an entity's authentication to form the node.

A node's private key never leaves its device. The Tailscale control plane collects and distributes only node public keys.

The control plane distributes a given node's public key to all other nodes it is allowed to communicate with. When two nodes in a tailnet communicate with each other, WireGuard uses their node keys to verify node authenticity and to establish end-to-end encryption.

Like machine keys, Tailscale handles node keys automatically, so users generally don't need to interact with node keys when using Tailscale or administering a tailnet.

A tailnet's nodes appear in the [Machines](https://console.tailscale.com/admin/machines) page of the Tailscale admin console.

## Identity's role in secure connections

When a node (the source) makes a connection request to another node (the destination), the [tailscaled daemon][docs-tailscaled] running on the destination node can look up the source's [Tailscale IP address][docs-ip-and-dns-addresses] and therefore determine which user or tags own the source node. Specifically, tailscaled looks for the IP address in the network map (netmap) that each node receives from the control plane. Among other things, each node's netmap contains the set of nodes for which it can connect, as permitted by grants in the tailnet policy file.

tailscaled can determine which user or tags own the source node, so tailscaled creates rules based on any grants and ports allowed for the source. tailscaled then directs WireGuard to establish the secure connection between the nodes, as described in [How connections are secured][ar-how-connections-are-secured].

A destination application responding to the source can use the [LocalAPI][xt-go-tailscale-ipn-localapi] to communicate with tailscaled to get more information about the source. The LocalAPI lets you get information such as which particular node made the request, its Tailscale IP address, and which user or set of tags own the source. The LocalAPI also lets you get information about any grants that the tailnet policy file permits for the source.

If you are using [Tailscale Serve][docs-serve], which lets you proxy traffic to a local service, you can use [identity headers][docs-serve-identity-headers] to get the Tailscale user associated with the source. Identity headers are populated only for users, not tagged devices.

## Identity's role in secure connections (cont. 1)

Also with Tailscale Serve, you can use [app capabilities headers][docs-serve-app-capabilities-headers] to get the [application capabilities][docs-grants-app-capabilities] permitted for the source (applies to both user devices and tagged devices). Application capabilities provide fine-grained permissions for specific features and functionality operating at higher application layers. This enables precise control over what actions nodes can perform, rather than just which network connections they can establish.

Tailscale identity is completely part of this flow, available to applications.
