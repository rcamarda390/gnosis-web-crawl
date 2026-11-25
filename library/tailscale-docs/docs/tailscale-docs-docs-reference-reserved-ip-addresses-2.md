---
title: "Reserved IP addresses: What this means for you"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/reserved-ip-addresses.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Reserved IP addresses: What this means for you."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-reserved-ip-addresses.md
---

# Reserved IP addresses

> Source: https://tailscale.com/docs/reference/reserved-ip-addresses.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Reserved IP addresses: What this means for you.

## What this means for you

You can use Tailscale IP addresses directly in access control list (ACL) rules and grants. For example, specify a device by its 100.x.y.z address in the src or dst fields. Keep in mind:

* Reserved ranges aren't assignable. Tailscale never assigns addresses from the reserved ranges (100.100.0.0/24, 100.100.100.0/24, or 100.115.92.0/23) to devices, so you don't need to account for them in your policies.

* Quad100 is device-local. Traffic to 100.100.100.100 stays on the local device and doesn't traverse your tailnet. You can't target Quad100 in access control policies.

* IP pools can't overlap reserved ranges. When configuring [IP pools][docs-ip-pool], ensure your ranges don't overlap with reserved addresses.

If you integrate Tailscale with third-party services, verify that your network infrastructure doesn't use the CGNAT range (100.64.0.0/10) for other purposes. Some internet service providers (ISPs) use this range, which can cause [CGNAT conflicts][docs-troubleshooting-cgnat].

## Troubleshooting

If you experience connectivity issues related to IP addresses, the following resources can help:

* CGNAT conflicts: If your ISP or another virtual private network (VPN) uses the 100.64.0.0/10 range, you might experience routing conflicts. Refer to [CGNAT conflicts][docs-troubleshooting-cgnat] for solutions, including how to disable IPv4 selectively or tailnet-wide.
* Multiple devices with the same IP: Two devices can have the same Tailscale IP address if you restore one from a backup or clone a file system. Refer to [multiple devices have the same 100.x IP address][docs-troubleshooting-duplicate-ip] to resolve this.
* DNS resolution issues: If [MagicDNS][docs-magicdns] isn't resolving device names, verify that your device can reach the Quad100 DNS resolver at 100.100.100.100:53. For Linux-specific issues, refer to [configuring Linux DNS][docs-linux-dns].
* Device connectivity: For general connectivity troubleshooting, refer to [troubleshoot device connectivity][docs-troubleshoot-connectivity].

[docs-100.x-addresses]: /docs/concepts/tailscale-ip-addresses

[docs-device-web-interface]: /docs/features/client/device-web-interface

[docs-hello-tsnet]: /docs/reference/examples/tsnet-hello-world

[docs-ip-pool]: /docs/reference/ip-pool

[docs-ipv6]: /docs/concepts/ipv6

[docs-linux-dns]: /docs/reference/linux-dns

[docs-magicdns]: /docs/features/magicdns

[docs-policy-syntax]: /docs/reference/syntax/policy-file

[docs-tailnet]: /docs/concepts/tailnet

[docs-troubleshoot-connectivity]: /docs/reference/troubleshooting/connectivity

[docs-troubleshooting-cgnat]: /docs/reference/troubleshooting/network-configuration/cgnat-conflicts

[docs-troubleshooting-duplicate-ip]: /docs/reference/troubleshooting/network-configuration/multiple-devices-same-100-x-ip-address

[docs-what-is-quad100]: /docs/reference/quad100

[xt-rfc-6598-cgnat]: https://www.rfc-editor.org/rfc/rfc6598.html

[xt-wiki-unique-local-address]: https://en.wikipedia.org/wiki/Unique_local_address
