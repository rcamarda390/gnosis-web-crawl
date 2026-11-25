---
title: "Connect to external services with IP block lists"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/ip-blocklist-relays.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect to external services with IP block lists."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-ip-blocklist-relays-2.md
---

# Connect to external services with IP block lists

> Source: https://tailscale.com/docs/concepts/ip-blocklist-relays.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect to external services with IP block lists.

Last validated Jan 5, 2026

If you're migrating from a traditional office network or a centralized VPN concentrator, you might have external servers that don't run Tailscale but still need their connections secured.

Third-party or internal services running on [serverless][docs-serverless] cloud providers such as Heroku might use an IP block list (sometimes called an IP allowlist). When a service uses an IP block list, the service expects all user traffic to originate from a single IP address or a few IP addresses. Because Tailscale doesn't need to send all traffic through a central concentrator, your user traffic will suddenly start arriving from all over the internet, running into the IP block list protections operated by your service provider.

## What is an IP block list?

Setting up secure links between devices in different locations often proves challenging. As a result, it's common to operate "internal use" services that still use internet-facing ports and IP addresses between devices in different locations and connect to those servers from their office locations. This is common with SSH, RDP (remote desktop protocol), and various web services.

The exposed port enables attacks from anywhere on the internet, including attacks such as port scanning, password guessing, infrastructure zero-days, and so on. Even if the service itself requires [encryption][docs-encryption] and multifactor authentication, a bug anywhere in the stack could result in a complete bypass of security protections.

To make these kinds of attacks more difficult, the best practice is to restrict which IP addresses are allowed to create connections to your service, usually at the firewall level. This makes your server invisible to most of the internet, so potential malicious actors don't know where to attack.

Unfortunately, IP block lists have a few flaws:

* IP block lists are, essentially, [*security by obscurity*][xt-wiki-security-obscurity]. If an attacker can discover which IP addresses are allowed to create connections—and this is not always too hard to guess—then a sufficiently dedicated attacker can forge packets from that address or take control of a device located at that address (for example, using a botnet), to talk to the server.

* Users are not all at a single location. Remote workers, multiple offices, or servers in various data centers generate traffic from different IP addresses. IP block lists need to become longer and longer to ensure that all those locations can access the service. And the longer the block list, the more ways an attacker can get in.

## What is an IP block list? (cont. 1)

* Cloud VPCs make IP address propagation even worse. If you have internal services running in a cloud provider that accesses the internet using NAT gateways and elastic IP addresses, then your traffic might come from a variety of IP addresses, possibly entire subnets. This can require an extensive IP block list to cover, for example, whole AWS address blocks, just in case your services get allocated one of those blocks. This makes an attacker's job much easier because all they need to do is run their attack from one of those cloud providers and wait until they get allocated an IP address in one of your permitted subnets.

* To avoid this problem, some companies route all their internal traffic through a single VPN concentrator or central internet gateway, making all traffic appear to come from a single IP address. However, this approach adds a lot of latency for devices not near the central gateway (geographically). It also adds a single point of failure and a choke point for internet bandwidth.

Nevertheless, IP block-listed services are a fact of life. If you can't make a secure VPN tunnel to your service provider, for example, because you don't have the rights to install any software at the hosting provider or because a third-party operates the software, IP block lists are still considered the best practice (in addition to other [security measures][docs-security-hardening]).
