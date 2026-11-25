---
title: "What is Tailscale?"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/what-is-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use What is Tailscale?."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-what-is-tailscale-2.md
---

# What is Tailscale?

> Source: https://tailscale.com/docs/concepts/what-is-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use What is Tailscale?.

Last validated Sep 30, 2025

Tailscale is a Zero Trust identity-based connectivity platform that replaces your legacy VPN, SASE, and PAM and connects remote teams, multi-cloud environments, CI/CD pipelines, Edge & IoT devices, and AI workloads.

Out-of-the-box, Tailscale solves many networking headaches. It has a customizable configuration to meet the demands of managing a distributed workforce. Tailscale helps provision for internal self-hosted and external third-party applications. It scales for growth as your requirements change.

Tailscale is an ideal solution for [DevOps][co-solutions-devops], [IT][co-solutions-it], and [Security][co-solutions-security] teams.

## Technical details

Tailscale is a secure networking solution that streamlines connecting devices and services securely across different networks. It enables encrypted point-to-point connections using the open source [WireGuard][xt-wireguard] protocol, which means only devices on your private network can communicate with each other.

Tailscale creates a peer-to-peer mesh network (known as a tailnet). However, you can still use Tailscale like a traditional VPN by routing all traffic through an [exit node][docs-exit-node].

A user in Charleston connecting to a computer in New York City through a gateway in San Diego. This results in high latency because the gateway is on the opposite coast.

Figure 1(a). The central gateway may or may not be close to users, thus resulting in higher latency. Because traffic is centralized, it can also act as a bottleneck, slowing down connections further.

The same user in Charleston connecting to the New York City computer directly, thanks to Tailscale.

Figure 1(b). With Tailscale, each device is connected to the other directly, resulting in lower latency.

The Tailscale approach avoids centralization where possible, resulting in both [higher throughput][bl-more-throughput] and lower latency as network traffic can flow directly between devices. Additionally, decentralization improves stability and reliability by reducing single points of failure.

> Tip:
>
> For more information, refer to [how Tailscale works][bl-how-tailscale-works].

## Benefits

Some key advantages of Tailscale include secure and private connections between devices, a flexible network topology, and a streamlined setup. Tailscale is also cross-platform, infrastructure agnostic, and highly configurable. It supports the [features][co-features] you need and the [integrations][co-integrations] that you currently use.

> Tip:
>
> For more information, refer to [why Tailscale is right for you][co-why-tailscale].

## Streamlined setup

You can deploy a tailnet in minutes without requiring extensive configuration, server setup, and networking expertise. After you create an account, authenticating two or more devices automatically creates a tailnet with a sensible set of [default access policies][docs-acl-samples-allow-all-default-acl].

Connections between tailnet devices work seamlessly across firewalls and [Network Address Translation (NAT)][bl-how-nat-traversal-works] without requiring port forwarding or complex firewall rules. This "zero-config" approach dramatically reduces the technical barriers to implementing secure networking, making it accessible to technical and non-technical users.

## Security and privacy

The [Tailscale security model][co-security] is built on modern, proven technologies and best practices such as end-to-end [encryption][docs-encryption] and a [zero-trust architecture][docs-zero-trust]. At its core, Tailscale uses WireGuard, a state-of-the-art VPN protocol known for its security and performance. This foundation is enhanced by Tailscale's commitment to [compliance][co-security-compliance], [security policies][co-security-policies], and [security features][co-security-features] such as [access control policies][docs-access-control] and [Tailnet Lock][docs-tailnet-lock].
