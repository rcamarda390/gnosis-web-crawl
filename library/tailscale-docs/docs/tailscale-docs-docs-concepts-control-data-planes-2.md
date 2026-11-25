---
title: "Control and data planes: Coordination service (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/control-data-planes.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Control and data planes: Coordination service (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-control-data-planes.md
---

# Control and data planes

> Source: https://tailscale.com/docs/concepts/control-data-planes.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Control and data planes: Coordination service (cont. 1).

## Coordination service (cont. 1)

* Device metadata, such as [IP addresses][docs-ip-and-dns-addresses], Tailscale client versions, operating systems, and geographic location.
* Device public keys and certificates.
* Network configurations, such as [DNS][docs-dns] name servers and preferred DERP servers.
* Policies, such as access control policies, [device posture][docs-device-posture] policies, and other security policies.

Keeping this information on the coordination service helps ensure things like facilitating [NAT traversal][bl-how-nat-traversal-works] through DERP servers, keeping configurations in sync across the tailnet, ensuring enforcement of access control policies, and surfacing data on the admin console.

#### Authentication, authorization, and key distribution

While a traditional implementation of a centralized coordination service might manage authentication, Tailscale's coordination service does not handle user authentication. Authentication is outsourced to an [OAuth 2.0][docs-oauth-clients], [OpenID Connect][docs-sso-custom-oidc], or [identity provider][docs-sso-providers], which lets you maintain user accounts through an existing provider such as GitHub or Google. The coordination service does, however, manage authentication tokens and their lifecycles and enforce [access control][docs-access-control] policies.

All device public keys are stored on the coordination service. The coordination service only permits devices to access the public keys of devices and resources they're allowed to access. As a result, devices in a tailnet aren't aware of other devices unless you grant them access.

## Data plane

The data plane operates on individual devices within your tailnet, handling the actual movement of encrypted data between devices using the [WireGuard][docs-wireguard] protocol.

The data plane manages packet [encryption][docs-encryption], applies routing rules from the [control plane][ar-control-plane], and handles packet forwarding. It also establishes connections, continuously monitors connection health, manages bandwidth usage, and implements failover mechanisms when network conditions change.

* Device-to-device communication functions of the data plane include establishing WireGuard tunnels, encrypting and decrypting traffic, managing direct connections between devices, implementing UDP-based communication, and handling connection migration.
* Packet management functions of the data plane include forwarding encrypted packets between devices, applying routing rules to traffic, implementing packet filtering based on access control policies, managing packet queuing and prioritization, and handling packet fragmentation and reassembly.

[ar-control-plane]: #control-plane

[ar-coordination-server]: #coordination-server

[ar-data-plane]: #data-plane

[bl-how-nat-traversal-works]: /blog/how-tailscale-works

[bl-tailscale-key-management]: /blog/tailscale-key-management

[docs-access-control]: /docs/features/access-control

[docs-connection-types]: /docs/reference/connection-types

[docs-derp-servers]: /docs/reference/derp-servers

[docs-device-posture]: /docs/features/device-posture

[docs-dns]: /docs/reference/dns-in-tailscale

[docs-encryption]: /docs/concepts/tailscale-encryption

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-ip-and-dns-addresses]: /docs/concepts/ip-and-dns-addresses

[docs-oauth-clients]: /docs/features/oauth-clients

[docs-offline-coordination-server]: /docs/reference/coordination-server-down

[docs-sso-custom-oidc]: /docs/integrations/identity/custom-oidc

[docs-sso-providers]: /docs/integrations/identity

## Data plane (cont. 1)

[docs-subnets]: /docs/features/subnet-routers

[docs-tailnet]: /docs/concepts/tailnet

[docs-wireguard]: /docs/concepts/wireguard
