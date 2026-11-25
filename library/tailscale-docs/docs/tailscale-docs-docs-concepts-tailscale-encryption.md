---
title: "Tailscale encryption"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailscale-encryption.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale encryption."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-encryption-2.md
---

# Tailscale encryption

> Source: https://tailscale.com/docs/concepts/tailscale-encryption.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale encryption.

Last validated Jan 7, 2026

[Tailscale's architecture][bl-how-tailscale-works] provides end-to-end encryption for all network communications, whether devices [connect directly][docs-connection-types-direct-connections] or through a [relayed connection][docs-connection-types-relayed-connections]⎯regardless of whether they're on the same local network or across the globe. The architecture uses multiple layers of encryption across the control plane and data plane to secure device connections throughout your Tailscale network (known as a [tailnet][docs-tailnet]).

The following sections explain Tailscale's use of encryption across the [control and data planes][ar-control-and-data-planes], [during NAT traversal operations][ar-device-discovery-and-nat-traversal], and throughout the [Tailscale ecosystem][ar-encryption-across-tailscale].

> Note:
>
> The information here represents the current implementation state as of December 2024 and should not be interpreted as a commitment to maintain these exact mechanisms indefinitely. The cryptographic landscape continues to evolve, and Tailscale's implementations will likely adapt to incorporate new developments and address emerging security requirements.

## Control and data planes

The control and data planes are fundamental network components that work together to manage and execute network operations. Each plane has a distinct division of responsibilities to minimize the impact of security breaches and facilitate independent scalability. The [control plane][ar-control-plane] manages how data flows, which includes policy management, routing, resource management, and signaling (session management). The [data plane][ar-data-plane] executes instructions from the control plane. These include packet forwarding, packet processing, and traffic management. In effect, the control plane makes the decisions, and the data plane executes those decisions.

> Tip:
>
> [Explore the control plane, data plane, and the coordination server][docs-control-data-planes].

## Control plane

In Tailscale, the control plane performs many tasks, including device coordination, authentication, access control interpretation, and packet filter computation.

Control plane communication, which includes key exchange and coordinating device connections, employs a custom [Noise IK][xt-noise-ik]-based protocol with [X25519][xt-rfc-7748-x25519] as described in [RFC7748][xt-rfc-7748]. While it can operate directly over plain TCP in environments that allow it, it also supports being wrapped in TLS when necessary for compatibility or additional security requirements.

## Data plane

Tailscale's data plane uses [WireGuard][docs-wireguard] as its primary mechanism to encrypt communication between Tailscale devices. For more about WireGuard's cryptographic design, refer to the [WireGuard white paper][xt-wireguard-whitepaper].

Tailnet devices start out using a [DERP server][docs-derp-servers] to establish a connection, then transition to a direct connection if possible. If a direct connection isn't possible, devices fall back to a relayed connection using DERP servers. DERP servers never access your unencrypted data; they only handle WireGuard packets that are already encrypted.

The connection between devices and DERP servers are authenticated using a [NaCl box][xt-nacl-box] construction on top of TLS to verify that clients own their claimed WireGuard keys. This ensures only devices with the correct private key can establish a connection with the DERP server.

## Device discovery and NAT traversal

[Tailscale's NAT traversal engine][bl-how-nat-traversal-works] implements a custom UDP protocol for path discovery, using NaCl box for authenticated encryption. This protocol operates separately from the main WireGuard data plane, and can only influence the efficiency of connections, not the security of the data they carry.
