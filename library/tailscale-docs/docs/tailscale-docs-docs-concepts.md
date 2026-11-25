---
title: "Technical overviews"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Technical overviews."
relates_to:
---

# Technical overviews

> Source: https://tailscale.com/docs/concepts.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Technical overviews.

Last validated Feb 13, 2025

This section contains in-depth topics about networking and security in a Tailscale network (known as a tailnet).

## Networking and device connectivity

Tailscale modernizes your network through underlying technology to securely connect users, services, and devices.

[VPN from the couch to the office and HQ](by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-all-your-offices.md) — Tailscale's encryption, low latency, easy configuration, and robust access controls like SSO and MFA make it an ideal modern office VPN solution for remote and distributed workforces.

[Corporate VPN, explained](by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-corporate-vpn.md) — Secure your corporate VPN with direct device-to-device encryption, seamless identity provider integration, and flexible access controls.

[Deprecate complex physical network (wired and Wi-Fi) security schemes](by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-deprecated-physical-security.md) — Use Tailscale to move off of complex physical networks.

[Transparently interconnect microservices between data centers and pods](by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-interconnect-microservices.md) — Use Tailscale to transparently interconnect microservices between data centers and pods.

[Deploy internal apps anywhere, without changing firewall settings](by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-internal-apps-anywhere.md) — Deploying servers without modifying firewall settings using Tailscale.

[Connect to your corporate laptop no matter where you left it](by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-laptop-anywhere.md) — Connect to your corporate laptop no matter where it is.

[Connect to colleagues' local servers from anywhere](by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-local-team-server.md) — Discover how Tailscale helps you to securely connect to colleagues and servers.

[How Tailscale assigns IP addresses](by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-ip-and-dns-addresses.md) — Understand how Tailscale assigns stable IP addresses based on the device and authorization credentials.

[Device connectivity](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-device-connectivity.md) — Understand connectivity between Tailscale devices.

## Networking and device connectivity (cont. 1)

[DERP servers](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-derp-servers.md) — Tailscale uses Designated Encrypted Relay for Packets (DERP) servers for secure, low-latency connections in your tailnet. Customization options let you optimize device communication and NAT traversal.

[Client-side netmap caching](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-client-side-netmap-caching.md) — Use client-side netmap caching for continuous connectivity with peers in scenarios when the control plane is temporarily unavailable.

[CGNAT interoperability](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-cgnat-interoperability.md) — Disable the CGNAT drop rule to use Tailscale alongside networks that consume CGNAT address space.

[IPv4 vs. IPv6 FAQ](https://tailscale.com/docs/reference/faq/ipv6) — Answers to common questions around IPv6.

[Add multifactor authentication to any legacy service](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-multifactor-auth.md) — Explore how Tailscale integrates with SSO providers for authentication, including for 2FA/MFA.

[Replace site-to-site VPNs with Tailscale and WireGuard](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-subnet-site-to-site.md) — Use Tailscale for site-to-site VPN to forward network traffic between local networks.

[WireGuard VPN with a dynamic IP address](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-wireguard-dynamic-ip.md) — How WireGuard VPN works with dynamic IP addresses.

## Security, authentication, and encryption

Tailscale enforces secure authorization and encryption for tailnet traffic based on identity.

[Protect your SSH servers using Tailscale](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-ssh-over-tailscale.md) — Understand how Tailscale works well with SSH clients and SSH servers, improving security and offering a better user experience.

[Node keys](by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-node-keys.md) — How Tailscale uses node keys as the mechanism for which machines can join a tailnet.

[Tailscale encryption](by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-encryption.md) — Review how Tailscale uses encryption.

[Tailscale identity](by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-identity.md) — Understand how identity is established and used in Tailscale.
