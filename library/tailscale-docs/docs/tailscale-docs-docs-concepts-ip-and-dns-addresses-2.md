---
title: "How Tailscale assigns IP addresses: Tailscale IPv6 local address prefix"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/ip-and-dns-addresses.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use How Tailscale assigns IP addresses: Tailscale IPv6 local address prefix."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-ip-and-dns-addresses.md
---

# How Tailscale assigns IP addresses

> Source: https://tailscale.com/docs/concepts/ip-and-dns-addresses.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Tailscale assigns IP addresses: Tailscale IPv6 local address prefix.

## Tailscale IPv6 local address prefix

Tailscale IPv6 addresses are assigned from the [unique local address][xt-wikipedia-unique-local-address] prefix of fd7a:115c:a1e0::/48. For a complete list of IPv4 and IPv6 addresses that Tailscale reserves, refer to [reserved IP addresses][docs-reserved-ip-addresses].

Previously IPv6 addresses were assigned from fd7a:115c:a1e0:ab12::/64.

[docs-100.x-addresses]: /docs/concepts/tailscale-ip-addresses

[docs-cli]: /docs/reference/tailscale-cli

[docs-dns]: /docs/reference/dns-in-tailscale

[docs-filter-devices-search-bar]: /docs/features/access-control/device-management/how-to/filter#filter-with-the-search-bar

[docs-filter-devices]: /docs/features/access-control/device-management/how-to/filter

[docs-ip-pool]: /docs/reference/ip-pool

[docs-uninstall]: /docs/features/client/uninstall

[docs-reserved-ip-addresses]: /docs/reference/reserved-ip-addresses

[xt-wikipedia-unique-local-address]: https://en.wikipedia.org/wiki/Unique_local_address
