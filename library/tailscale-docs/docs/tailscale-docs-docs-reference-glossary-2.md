---
title: "Terminology and concepts: Key expiry"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/glossary.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Terminology and concepts: Key expiry."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-glossary.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-glossary-3.md
---

# Terminology and concepts

> Source: https://tailscale.com/docs/reference/glossary.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminology and concepts: Key expiry.

## Key expiry

Key expiry is the end of the validity period for a cryptographic key. An expired key can no longer encrypt or decrypt data, nor authenticate a device to a Tailscale network.

Using Tailscale means you never have to manage [encryption][docs-encryption] keys directly. Tailscale automatically expires keys and requires them to be regenerated at regular intervals. You can disable key expiry for long-lived devices from the admin console.

## MagicDNS

[MagicDNS][docs-magicdns] automatically registers memorable hostnames for devices in your Tailscale network. It also extends and improves DNS functionality.

## NAT traversal

NAT is an acronym for [network address translation][xt-wikipedia-nat]. [NAT traversal][bl-how-nat-traversal-works] is a way to connect devices across the internet through barriers such as firewalls. Most internet devices can't talk to each other because of firewalls and devices that do network address translation. [NAT traversal works][bl-how-tailscale-control-plane] around these barriers, allowing [data to traverse the network][ar-nat-traversal].

## Network topology

A network topology is an arrangement of devices in a network. It shows the connections between them. Examples of network topologies include star, bus, hub-and-spoke, mesh, and hybrid.

Traditional virtual private networks (VPNs) use a [hub-and-spoke topology][bl-tailscale-how-hub-spoke]. Each device communicates with another in this setup by sending all traffic through a central gateway device. Tailscale operates as a [mesh topology][bl-how-tailscale-mesh-networks] where each device can talk directly to others using [NAT traversal][ar-nat-traversal].

## Node

A node is a combination of a user and a [device][ar-device].

## Overlay network

An overlay network is a virtual network built on top of the [underlay][ar-underlay-network] network, where nodes communicate using logical addresses and encrypted tunnels independent of the underlay's addressing or topology. Tailscale forms an overlay network (the [tailnet][ar-tailnet]) that gives each node a stable identity and IP address, regardless of how the underlay changes.

## Peer

A peer is another [node][ar-node] that your device is trying to talk to. A peer might or might not be in the same domain.

## Relay

A relay is an intermediary server that passes data between two or more devices in a network. Tailscale uses a special type of globally distributed relay server called [Designated Encrypted Relay for Packets (DERP)][docs-derp-servers]. DERP relay servers function as a fallback to connect devices when NAT traversal fails.

## Split tunnel

Split tunnel, as opposed to [full tunnel][ar-full-tunnel], describes a VPN configuration where only some traffic (specific IP ranges, domains, or subnets) is sent through the VPN, while all other traffic goes directly to the internet by using the device's local internet gateway. In Tailscale, this means only traffic destined for other Tailscale [devices][ar-device], [subnet routers][docs-subnets], or [app connectors][docs-app-connectors] uses the tailnet, leaving general internet traffic untouched.

## SSO

SSO is an acronym for [single sign-on][docs-sso-providers]. Single sign-on lets users log in to one site using the identity of another.

## Tailnet

A [tailnet][docs-tailnet] is another term for a Tailscale network, which is an interconnected collection of users, devices, and resources. The network has a [control plane][docs-control-plane] and a [data plane][docs-data-plane] that work in unison to manage access and send data between devices.

There are personal and organization tailnets. A personal tailnet is a shared domain single-user tailnet (like gmail.com). An organization tailnet is a custom domain tailnet (like example.com),

## Tailnet policy file

The tailnet policy file stores your Tailscale network's access rules, along with other tailnet configuration items. It uses [human JSON (HuJSON)][xt-gh-tailscale-hujson] and conforms to the [Tailscale policy syntax][docs-policy-syntax].

## Tailscalar

A Tailscalar is a Tailscale employee.
