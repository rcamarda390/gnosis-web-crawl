---
title: "Subnet routers: How subnet routers work"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/subnet-routers.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Subnet routers: How subnet routers work."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-subnet-routers.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-subnet-routers-3.md
---

# Subnet routers

> Source: https://tailscale.com/docs/features/subnet-routers.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Subnet routers: How subnet routers work.

## How subnet routers work

Subnet routers function as networking bridges that connect separate network environments under a unified access model. They operate at the network layer to facilitate communication between your Tailscale network and traditional subnet-based networks.

A subnet router connects subnets, which are parts of a larger network. In Tailscale, a subnet router is a device in your tailnet that you use as a gateway to advertise routes to other devices. This lets devices connect to your tailnet without installing the Tailscale client.

Any device that uses the subnet router as a gateway is considered *behind* the subnet router. Subnet routers use Source Network Address Translation (SNAT) by default. When SNAT is enabled, traffic from a device behind a subnet router appears to come from the router itself, not the original device. If preserving the original source IP address is important for your use case, you can [disable SNAT][ar-disable-snat] to maintain the original device's IP address in the traffic packets.

> Note:
>
> ### Subnet routers and exit nodes
>
> Subnet routers and exit nodes serve different purposes in the Tailscale ecosystem, though they both involve routing traffic. Understanding the distinction helps you deploy the right solution for your networking needs.
>
> Exit nodes route outbound internet traffic from your tailnet devices, effectively functioning as VPN servers. When you connect to an exit node, your internet traffic appears to come from the exit node's location. This is useful for accessing geo-restricted content or improving privacy. In contrast, subnet routers provide access to specific private subnets. They enable tailnet devices to reach non-Tailscale devices within those subnets, but don't affect internet traffic routing. If you need to access private networks like office LANs or cloud VPCs, subnet routers are the appropriate solution.

## Set up a subnet router

Setting up a subnet router involves installing Tailscale on a device that will act as the gateway, configuring it to advertise routes, and ensuring proper access controls. This process requires administrative access to both the subnet router device and your Tailscale network.

You can use almost any device that runs the Tailscale client as a subnet router. To configure a device to run as a subnet router, use the instructions below or refer to the [quickstart guide][docs-quick-start-subnets].

1. [Install the Tailscale client][ar-install-tailscale-client].
2. [Connect to Tailscale as a subnet router][ar-connect].
3. [Enable subnet routes from the admin console][ar-enable-subnet-routes].
4. [Add access rules for advertised subnet routes][ar-add-access-rules].
5. [Verify your connection][ar-verify-connection].
6. [Use your subnet routes from other devices][ar-use-subnet-routes].

## Install the Tailscale client

The first step in creating a subnet router is installing the Tailscale client on the device that will serve as your gateway. Installation procedures vary by platform, but the process is straightforward across supported operating systems.

#### Linux

[Download and install Tailscale][co-download-linux] onto the device you plan to use as a subnet router.

#### macOS

[Download and install Tailscale][co-download-mac] onto the device you plan to use as a subnet router. Each of the [three macOS variants][docs-macos-variants] supports running as a subnet router.

#### tvOS

[Download and install Tailscale][docs-appletv-install-tailscale-on-tvos] onto the Apple TV you plan to use as a subnet router.

#### Windows

[Download and install Tailscale][co-download-mac] onto the device you plan to use as a subnet router.

#### Android

[Download and install Tailscale][co-download-android] onto the device you plan to use as a subnet router.
