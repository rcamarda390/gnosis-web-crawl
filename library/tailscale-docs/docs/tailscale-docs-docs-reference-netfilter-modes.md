---
title: "Tailscale netfilter modes"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/netfilter-modes.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale netfilter modes."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-netfilter-modes-2.md
---

# Tailscale netfilter modes

> Source: https://tailscale.com/docs/reference/netfilter-modes.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale netfilter modes.

Last validated Dec 29, 2025

> Note:
>
> This topic applies only to Linux devices running Tailscale.

[Netfilter][xt-netfilter] is a framework built into the Linux kernel that provides hooks at key points in the networking stack that let you inspect, modify, drop, and redirect packets as they flow through the system. It's the underlying engine for firewall tools like [iptables][xt-iptables] and [nftables][xt-nftables]. By default, when you install Tailscale on a Linux device, Tailscale creates its own firewall rules and configures them to be evaluated automatically. This approach lets Tailscale manage its required rules while preserving your ability to add custom rules when needed.

This default configuration (on mode) works for most deployments, but there are other Tailscale netfilter modes, including nodivert and off. You might consider using another mode and customizing Tailscale's netfilter behavior in the following scenarios:

* You need exceptions to Tailscale's [CGNAT][xt-cgnat] traffic filtering. For example, you might need exceptions when other software conflicts with Tailscale's automatic rule management.
* You need to prevent [tailscaled][docs-tailscaled] from periodically repositioning its rules to ensure they're evaluated first.
* You need other firewall rules evaluated before Tailscale's rules.

You can customize how Tailscale integrates with netfilter by setting the netfilter mode. There are several places where you can configure netfilter mode in Tailscale including the tailscaled configuration file's netfilterMode option and the [Tailscale CLI][docs-cli] --netfilter-mode flag (which applies to tailscale up, tailscale login, and tailscale set).

## Netfilter mode options

Tailscale has three netfilter mode options: on, nodivert, and off. These values are the same for the Tailscale CLI flag (--netfilter-mode) and the Tailscale daemon configuration file value (netfilterMode).

| Mode                      | Description                                                                                                                     |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| [on][ar-on]             | (Default) Tailscale creates its firewall rules and ensures they're evaluated for relevant traffic.                              |
| [nodivert][ar-nodivert] | Tailscale creates its firewall rules but does not activate them. Traffic does not automatically flow through Tailscale's rules. |
| [off][ar-off]           | Tailscale does not create or manage any firewall rules. You must write all required rules yourself.                             |

## on

On is the default mode. When using on mode, Tailscale creates firewall rules and ensures they're evaluated for relevant traffic. How Tailscale integrates depends on which tool is in use:

* With iptables: Tailscale creates custom chains and inserts [jump rules][xt-netfilter-jumps] at the start of the built-in chains (INPUT and FORWARD in the filter table, POSTROUTING in the nat table) to direct traffic through its rules.
* With nftables: Tailscale creates its own table containing chains that are [registered directly at hooks][xt-netfilter-chains] with high priority, ensuring its rules are evaluated early.

Tailscale's rules enforce several security policies:

* Accept tailnet traffic: Traffic arriving through the tailscale0 interface is accepted.
* Prevent CGNAT spoofing: Traffic from the CGNAT range (100.64.0.0/10) that does not arrive through the tailscale0 interface is dropped. This prevents attackers from spoofing [Tailscale IP addresses][docs-100.x-addresses] on other interfaces.
* Accept Tailscale protocol traffic: UDP traffic on Tailscale's listening port is accepted to maintain connectivity.
* Enable routing features: Forwarded traffic is marked and accepted appropriately for [subnet routing][docs-subnets] and [exit node][docs-exit-nodes] functionality.

When set to on, Tailscale periodically verifies its rules remain positioned for early evaluation. If other software changes this, Tailscale restores its configuration.
