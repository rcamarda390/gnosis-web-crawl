---
title: "Firewall mode in tailscaled"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/firewall-mode.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Firewall mode in tailscaled."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-firewall-mode-2.md
---

# Firewall mode in tailscaled

> Source: https://tailscale.com/docs/features/firewall-mode.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Firewall mode in tailscaled.

Last validated Dec 29, 2025

Firewall mode for [tailscaled][docs-tailscaled] refers to a router's selection among two firewall utilities,
iptables and nftables, to manipulate firewalls (using [netfilter][docs-netfilter-mode]). This applies to Linux devices only. Up until Tailscale v1.48.0, Tailscale relied only on iptables to set firewall rules. As nftables is increasingly popular for its performance benefits, we added support to use nftables to manage Tailscale's firewall rules from the nftables Netlink API.

Our way of manipulating firewall rules through iptables is by using the iptables binary. When Tailscale is running in iptables firewall mode, there must be a compatible iptables binary in the system PATH. On the other hand, we manipulate nftables through the nftables Netlink API, so it doesn't depend on the nft binary.

The use of nftables doesn't work in Tailscale when the Netlink API is disabled for [userspace networking mode][docs-userspace-networking], which is not a common scenario.

## How to set the firewall mode

> Note:
>
> Using the TS_DEBUG_FIREWALL_MODE environment variable to set the firewall mode is a temporary measure. Its use is subject to change and should not be considered as permanently supported.

Tailscale has a work-in-progress feature to detect whether the host system is currently using iptables or nftables
so that it will also use the same firewall interface. It is possible to opt-in to this detection by setting the TS_DEBUG_FIREWALL_MODE
environment variable to auto. It is also possible to explicitly test the specific firewall modes by setting TS_DEBUG_FIREWALL_MODE
to one of the values below.

| Value        | Description                                                                      |
| ------------ | -------------------------------------------------------------------------------- |
| auto       | A [heuristic][ar-heuristic] is used to decide between iptables and nftables. |
| iptables   | iptables is used.                                                              |
| nftables   | nftables is used.                                                              |
| No value set | The default of iptables is used.                                               |

When using the TS_DEBUG_FIREWALL_MODE environment variable, set it in /etc/default/tailscaled.

## Firewall mode heuristic

When TS_DEBUG_FIREWALL_MODE is set to auto, Tailscale will detect the firewall mode that other software on the system
is already using. Tailscale will prefer nftables over iptables in the event that both are in use at the same time.
When neither the iptables binary nor the nftables Netlink API are available, Tailscale will fall back to a degraded
operation that may result in reduced performance or increased CPU usage. Packet filtering for traffic in and out of
Tailscale is always performed by packet filtering internal to Tailscale itself, so this configuration does not affect the
security of a Tailscale node or tailnet.

## Examples

To set iptables as the firewall mode (this is the default if you don't set TS_DEBUG_FIREWALL_MODE):

```shell
TS_DEBUG_FIREWALL_MODE=iptables
```

To set nftables as the firewall mode:

```shell
TS_DEBUG_FIREWALL_MODE=nftables
```

To let Tailscale use the [heuristic][ar-heuristic] to set the firewall mode:

```shell
TS_DEBUG_FIREWALL_MODE=auto
```
