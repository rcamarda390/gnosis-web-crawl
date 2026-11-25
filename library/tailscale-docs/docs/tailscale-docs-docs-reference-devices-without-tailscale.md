---
title: "Connecting without installing Tailscale"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/devices-without-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connecting without installing Tailscale."
relates_to:
---

# Connecting without installing Tailscale

> Source: https://tailscale.com/docs/reference/devices-without-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connecting without installing Tailscale.

Last validated Aug 1, 2025

In most cases, we recommend [installing Tailscale][co-download] directly on devices you want to connect to. It just works, and requires no configuration as devices move between networks.

However, sometimes you don't want to, or can't install Tailscale directly:

* Incrementally migrating to Tailscale from a large number of existing networks
* Incrementally migrating to Tailscale from a cloud provider's own virtual private cloud (VPC) offering
* Connecting to appliances you can't install software on (for example, gaming consoles, smart appliances, IoT devices)
* Connect to devices running unsupported operating system

In these cases, you can run a device called a [subnet router][docs-subnets] and relay traffic between your Tailscale network and these devices.

For more information, read our topic about [subnet routers →][docs-subnets]

[co-download]: /download

[docs-subnets]: /docs/features/subnet-routers
