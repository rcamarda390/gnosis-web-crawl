---
title: "Site-to-site networking"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/site-to-site.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Site-to-site networking."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-site-to-site-2.md
---

# Site-to-site networking

> Source: https://tailscale.com/docs/features/site-to-site.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Site-to-site networking.

Last validated Sep 29, 2026

Site-to-site networking (also known as [layer 3 (L3) routing][docs-osi]) creates a bridge between two or more distinct networks, letting devices in different subnets communicate with each other without a direct connection. You can create a site-to-site connection using Tailscale [subnet routers][docs-subnets], which lets you connect entire networks (such as different physical locations or cloud environments) together securely through your Tailscale network (known as a tailnet). Example use cases include connecting branch offices to a central office or connecting cloud environments to on-premises networks.

Using Tailscale to create a site-to-site connection is a powerful alternative to traditional methods of connecting networks, such as [VPNs][xt-wiki-vpn] or [multi-protocol label switching (MPLS)][xt-wiki-multiprotocol-label-switching], which often require complex configuration and management. It lets you leverage Tailscale's encrypted connections to securely connect networks without complicated configurations or management overhead.

## Requirements and limitations

The subnets and subnet router devices within a tailnet must meet the following requirements for site-to-site networking to work:

* The subnets must not have identical [CIDR][xt-wiki-cidr] ranges. If you need multiple subnet routers advertising the exact same subnet (for example, two routers both advertising 10.0.0.0/24), use [high availability][docs-high-availability] or [4via6 subnet routing][docs-4via6-subnets].
* Both subnet routers must use a Linux-based operating system.

### Overlapping subnet routes with different prefix lengths

Tailscale supports subnet routers advertising overlapping routes with different prefix lengths. When multiple subnet routers advertise overlapping subnets, Tailscale uses longest prefix matching (LPM) to route traffic to the most specific route available.

For example, if you have:

* Subnet router A advertising 10.0.0.0/16
* Subnet router B advertising 10.0.0.0/24

Traffic will be routed as follows:

* 10.0.0.1 routes through subnet router B (matched by the more specific /24 route)
* 10.0.1.1 routes through subnet router A (only matched by the /16 route)

This behavior follows standard IP routing principles and can be useful for scenarios where you want more granular control over routing for specific subnets within a larger address space.

## Create a site-to-site connection

Creating a site-to-site connection involves configuring a device in each subnet to act as a subnet router, approving the subnet routers from the [Machines](https://console.tailscale.com/admin/machines) of the admin console, updating the tailnet access control policies, and configuring the devices in each subnet to use the designated subnet router for the correct routes.

## Step 1: Select a subnet router

The first step is to select a device within the subnet to act as the designated subnet router. This device must use a Linux-based operating system.

## Step 2: Configure the subnet router

After selecting a device in the subnet to function as the subnet router, you must configure it to act as a subnet router. Configuring the subnet router involves [installing the Tailscale client][docs-installation], enabling IP address forwarding, starting the Tailscale client with the correct configuration options, and configuring the device's iptables settings.

#### IP address forwarding

\[Missing snippet: EnableIPForwarding.mdx]

#### Subnet router configuration options

Configuring a device as a subnet router involves specifying the subnet routes to advertise, disabling source network address translation (SNAT), and enabling the device to accept routes. You can use the [tailscale up][docs-cli-up] or [tailscale set][docs-cli-set] CLI commands to set these configuration options.
