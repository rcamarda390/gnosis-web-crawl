---
title: "Tailscale identity: How connections are secured"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailscale-identity.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale identity: How connections are secured."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-identity.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-identity-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-identity-5.md
---

# Tailscale identity

> Source: https://tailscale.com/docs/concepts/tailscale-identity.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale identity: How connections are secured.

## How connections are secured

A secure connection between two nodes relies on WireGuard public/private key pairs. Each node is aware of the public keys of the nodes for which it has access, because the Tailscale control plane distributes the public keys. When two nodes try to connect, WireGuard uses the node keys to cryptographically authenticate the nodes. If node authentication succeeds, WireGuard creates a symmetric key. WireGuard distributes the symmetric key to only those two nodes. The nodes use the symmetric key to encrypt and decrypt the packets that are exchanged during the connection.

For more information about the cryptographic underpinnings for establishing a secure connection, refer to [Key management characteristics of the Tailscale Control Protocol][bl-tailscale-key-management] and WireGuard's [Protocol][xt-wireguard-protocol] topic.

## Tailscale automatic management of keys

Using WireGuard without Tailscale requires users to manually generate and distribute the keys that make end-to-end encryption possible. Tailscale, built on top of WireGuard, automatically handles key generation and distribution, so users benefit by not needing to perform the manual steps.

## How devices, nodes, and user accounts relate

A single device can be registered with multiple tailnets. The Tailscale client lets you choose with tailnet to use. For example, you can switch between your personal tailnet and your company tailnet. Each of those are separate logical nodes, as they each have their own node key. They are also tied to different identities, such as your personal email address versus your work email address.

A node however belongs to only a single tailnet. For example, a user's laptop operating system can be an active node in only one tailnet at a time. However, if that user's laptop is running Tailscale in Docker containers or in tsnet applications in userspace mode, it is possible for multiple Tailscale clients, each running as their own node, to run on a single laptop. Each of these clients runs as a separate service with different IP addresses, access control rules, and user identity.

A user may have multiple email accounts, for example, a personal email account and a work email account. From Tailscale's perspective, these accounts are distinct and unrelated, even if the user logs in to those accounts on the same device.

## Joining a tailnet on a new device

In this example, Amelie has approval to join the yak-bebop tailnet. Amelie installs the Tailscale client on a laptop named Amelie-laptop. During installation, Tailscale creates a machine key for the laptop, and now Tailscale knows this laptop through its machine key (it doesn't matter what the machine name is). Next, Tailscale prompts Amelie to log in. Specifically, the Tailscale client presents a URL provided by the Tailscale control plane to Amelie in the laptop's preferred web browser, and an OAuth 2.0 flow is done over TLS. Amelie logs in as Amelie@example.com and is authenticated by the identity provider set up for their email address. Because this is the first authentication of Amelie@example.com on Amelie-laptop, Tailscale creates a tailnet node based on the authenticated Amelie@example.com entity tied to the machine key that was just created. As part of creating the node, Tailscale creates a node public/private key pair. The Tailscale control plane sends the node public key to the nodes for which this new node has access. The control plan sends to the new node the public keys of the nodes for which the new node has access. This lets the new node connect to other nodes on tailnet yak-bebop.

If tailnet yak-bebop requires [device approval][docs-device-approval], Tailscale won't distribute the node public key, nor share public keys from other devices with Amelie-laptop, until a yak-bebop network administrator [provides approval][docs-device-approval-approve] for the Amelie-laptop device.
