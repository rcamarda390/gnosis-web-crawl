---
title: "Reserved IP addresses"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/reserved-ip-addresses.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Reserved IP addresses."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-reserved-ip-addresses-2.md
---

# Reserved IP addresses

> Source: https://tailscale.com/docs/reference/reserved-ip-addresses.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Reserved IP addresses.

Last validated Jan 12, 2026

Tailscale assigns each device in your [tailnet][docs-tailnet] a unique [Tailscale IP address][docs-100.x-addresses] from the Carrier-Grade NAT (CGNAT) range defined in [RFC 6598][xt-rfc-6598-cgnat]. This range doesn't conflict with common private network ranges like 10.0.0.0/8 or 192.168.0.0/16.

Tailscale reserves specific addresses within this range for internal services and device management. This topic helps you understand these reservations when configuring [IP pools][docs-ip-pool], writing [access control policies][docs-policy-syntax], or troubleshooting connectivity.

The following table lists the reserved IP addresses and ranges used by Tailscale:

## Reserved IP addresses (continued 1)

| Address or range      | Purpose                                                                                                                                                                                             |
| :-------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 100.64.0.0/10       | The [CGNAT range][xt-rfc-6598-cgnat] Tailscale uses for [device IP addresses][docs-100.x-addresses] (100.64.0.0 through 100.127.255.255).                                                       |
| 100.100.0.0/24      | Tailscale internal use. Unavailable for [IP pools][docs-ip-pool].                                                                                                                                   |
| 100.100.100.0/24    | Tailscale internal use. Unavailable for [IP pools][docs-ip-pool].                                                                                                                                   |
| 100.100.100.100     | [Quad100][docs-what-is-quad100], a device-local service address. Provides a [DNS resolver][docs-magicdns] on port 53 and a [device management interface][docs-device-web-interface] on port 80. |
| 100.115.92.0/23     | Tailscale internal use. Unavailable for [IP pools][docs-ip-pool].                                                                                                                                   |
| fd7a:115c:a1e0::/48 | The [IPv6 unique local address][xt-wiki-unique-local-address] prefix Tailscale uses for [device IPv6 addresses][docs-ipv6].                                                                         |
| fd7a:115c:a1e0::53  | IPv6 equivalent of [Quad100][docs-what-is-quad100]. Provides the same DNS resolver and device management services.                                                                                  |

## Reserved IP addresses (continued 2)

| Address or range      | Purpose                                                                                                                                                                                             |
| :-------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 100.101.102.103     | Reserved for the [tshello][docs-hello-tsnet] example service.                                                                                                                                     |
