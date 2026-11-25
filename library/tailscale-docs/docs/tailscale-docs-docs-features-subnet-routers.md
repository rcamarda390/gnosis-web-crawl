---
title: "Subnet routers"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/subnet-routers.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Subnet routers."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-subnet-routers-2.md
---

# Subnet routers

> Source: https://tailscale.com/docs/features/subnet-routers.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Subnet routers.

Last validated Sep 29, 2026

> Note: Subnet routers are available for [all plans](https://tailscale.com/pricing).

Subnet routers let you extend your Tailscale network (known as a tailnet) to include devices that don't or can't run the Tailscale client. They act as gateways between your tailnet and physical subnets, enabling secure access to legacy devices, entire networks, or services without installing Tailscale everywhere. This capability maintains Tailscale's security model while providing flexibility for complex network environments.

> Note:
>
> The following related video provides additional context and examples.

[Subnet Routers | Tailscale Explained (video)](https://www.youtube.com/watch?v=UmVMaymH1-s)

## Why it matters

When designing a secure network, installing the Tailscale client directly on each device provides the best security and performance through end-to-end [encryption][docs-encryption]. However, network administrators frequently encounter situations where direct installation isn't feasible. Devices like printers often lack the capability to run Tailscale, and in large environments such as [AWS VPCs][docs-install-aws] or legacy networks undergoing gradual modernization, installing clients on every endpoint becomes impractical.

Subnet routers bridge this gap by functioning as gateways that relay traffic between your tailnet and conventional subnet-based networks. They maintain Tailscale's security model by respecting [access control policies][docs-access-control] while extending connectivity to non-Tailscale devices. This approach offers a practical balance between security and connectivity requirements.

An important consideration for organizations is that devices behind subnet routers don't count toward your [pricing plan's device limit][co-pricing]. Nevertheless, when possible, installing Tailscale directly on devices remains preferable for optimal performance, security, and configuration simplicity.

## Benefits

The subnet router approach provides several important advantages for network administrators and organizations. Each benefit addresses specific challenges in modern network environments.

* Connect legacy devices—include devices that can't run the Tailscale client in your Tailscale network.
* Integrate entire networks—connect large networks, such as AWS VPCs, without installing Tailscale on each device.
* Gradual deployment—phase in Tailscale adoption by connecting existing network segments through subnet routers.
* Maintain access control—subnet routers respect Tailscale's access control policies, maintaining security across your network.

## Use cases

Subnet routers solve practical problems in various network environments by extending Tailscale's secure connectivity model. These use cases represent common deployment scenarios where subnet routers provide substantial value.

* Managed service access—securely connect to cloud-managed services like Amazon RDS or Google Cloud SQL without exposing them to the public internet.
* Cloud network integration—seamlessly connect cloud VPCs or other cloud network segments to your Tailscale network.
* Device connectivity—make devices like printers or cameras accessible to remote Tailscale users without needing to install the Tailscale client.
