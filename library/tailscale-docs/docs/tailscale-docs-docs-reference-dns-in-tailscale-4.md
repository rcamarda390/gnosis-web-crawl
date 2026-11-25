---
title: "DNS in Tailscale: Override DNS servers"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/dns-in-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use DNS in Tailscale: Override DNS servers."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-dns-in-tailscale.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-dns-in-tailscale-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-dns-in-tailscale-5.md
---

# DNS in Tailscale

> Source: https://tailscale.com/docs/reference/dns-in-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DNS in Tailscale: Override DNS servers.

## Override DNS servers

By default, devices in your tailnet prefer their local DNS settings and only use the tailnet's DNS servers when needed. However, you might want to prevent devices in your tailnet from using their local DNS settings. For example, you might want to:

* Ensure devices have access to private DNS records.
* Prevent devices from using untrusted nameservers.
* Require all traffic to go through a specific DNS server that filters traffic.

Tailscale lets you force any device in your tailnet to use your tailnet DNS settings instead of its local DNS settings. To force tailnet devices to use the tailnet-defined DNS settings, enable Override DNS servers. When enabled, devices connected to your tailnet ignore their local DNS settings and always use the global nameservers defined for the tailnet.

On Linux hosts that use systemd-resolved, names under a search domain that another interface received from DHCP still resolve through that interface. For the cause and workarounds, refer to [Configuring Linux DNS][docs-linux-dns-resolved-override].

To override DNS server settings:

1. Go to the [DNS](https://console.tailscale.com/admin/dns) page of the admin console.
2. Under Global nameservers, enable Override DNS servers.

> Note:
>
> Make sure all devices in your tailnet have access to your global nameservers before you force them to use the tailnet DNS settings. If an [ACL][docs-acls] or [grant][docs-grants] prevents a device from accessing the global nameserver for the tailnet, the device won't be able to resolve DNS queries.

## The order of DNS resolvers

You might expect to be able to give an operating system a list of DNS nameservers in order, and that operating system will try each of those nameservers in sequence to find a given domain.

However, as increasingly more systems and software applications require a connection to the internet to function, even small delays or rare hiccups in DNS lookup can result in a degraded user experience. In response, many modern operating systems have adopted more complicated rules for how to optimize response time when multiple DNS nameservers are available.

For example, operating systems might:

* Query nameservers in order, with small delays in between each attempt.
* Query all nameservers in parallel.
* Change the order of nameservers based on past performance.
* Change the order of nameservers based on known geographic proximity.
* Load balance queries between nameservers.

Because each operating system handles resolver ordering a little differently, Tailscale cannot guarantee that the DNS resolvers you add to the [DNS](https://console.tailscale.com/admin/dns) page of the admin console will be queried in the exact order that you've specified. Depending on your DNS settings and your operating system, Tailscale either proxies all DNS requests (in which case Tailscale queries all nameservers in parallel and uses the quickest response) or defers to the operating system.

If you need nameservers to be in a specific order because you expect one of them (such as a private DNS service you run) to have different responses than the others. In that case, you're probably better off using the [split DNS feature][ar-split-dns] or setting up conditional forwarding on your private DNS service and only using that resolver in your settings.

[ar-global-nameservers]: #global-nameservers

[ar-magicdns]: #magicdns

[ar-split-dns]: #restricted-nameservers

[ar-tailscale-dns-settings]: #tailscale-dns-settings

[ar-the-order-of-dns-resolvers]: #the-order-of-dns-resolvers
