---
title: "Terminology and concepts"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/glossary.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Terminology and concepts."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-glossary-2.md
---

# Terminology and concepts

> Source: https://tailscale.com/docs/reference/glossary.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Terminology and concepts.

Last validated Jan 12, 2026

## Access control lists

An [access control list][docs-acls] (ACL) manages system access using rules in the [tailnet policy file][ar-tailnet-policy-file]. You can use ACLs to filter traffic and enhance security by managing who and what can use which resources.

## tags

A [tag][docs-tags] lets you assign an [identity][ar-identity-provider] (that's separate from human users) to [devices][ar-device]. You can use tags in your [access rules][docs-acls] to restrict access.

## admin console

The admin console is the central location to manage your Tailscale network (known as a [tailnet][ar-tailnet]). You can manage devices on your network, users and their permissions, and settings such as key expiry. The admin console also informs you if an update to the Tailscale client is available for your device. When you make changes from the admin console, the [coordination server][docs-coordination-server] updates the changes to your tailnet immediately.

You can access the admin console at [admin console](https://console.tailscale.com/admin).

## API

API is an acronym for application programming interface. APIs define a set of rules to interact with an application or service programmatically. The [Tailscale API][co-api] lets you manage your Tailscale account and tailnet.

## CLI

CLI is an acronym for command line interface. The Tailscale [CLI][docs-cli] includes a robust set of commands with functionality that GUI applications might not have. The Tailscale CLI is installed automatically when you install Tailscale on Linux, macOS, or Windows.

## Client

The Tailscale client is a software application that runs on a device so the device can join and participate in a [tailnet][ar-tailnet]. The client uses the [WireGuard][ar-wireguard] protocol to create encrypted peer-to-peer connections. The client is available for multiple operating systems. Much of the client code is [open source][co-open-source].

## Coordination server

A [coordination server][docs-coordination-server] is a central server that maintains a connection to all devices in your [Tailscale network][ar-tailnet]. It manages [encryption][docs-encryption] keys, network changes, access policy changes, and maintains a connection to all devices in your Tailscale network. The coordination server is part of the [control plane][docs-control-plane], not the [data plane][docs-data-plane]. It avoids being a performance bottleneck by not relaying traffic between devices.

## Device

A device is anything other than a user. It can be physical or virtual and sends, receives, or processes data on your Tailscale network.

## Device key

A device key is a unique public and private key pair for a specific [device][ar-device]. More than one user can use a device key, but each device can only have one device key. The combination of a specific user with a device key represents a unique device.

## Firewall

A firewall limits what network traffic can pass between two points. Firewalls can be hardware-based or software-based. Tailscale includes a built-in firewall, defined by the domain's [access rules][docs-acls].

## Full tunnel

With a traditional virtual private network (VPN), full tunnel describes a configuration where all traffic from a client is sent through the VPN, including internet-bound traffic. With Tailscale, you can route all internet-bound traffic by setting a device on your network as an [exit node][docs-exit-nodes]. If your clients are configured to use an exit node and also have routes or connectivity to other Tailscale [devices][ar-device], [subnet routers][docs-subnets], or [app connectors][docs-app-connectors], then Tailscale will still operate as a [split tunnel][ar-split-tunnel] VPN, routing traffic directly to each endpoint without routing traffic through the exit node first.

## Identity Provider

An identity provider is a method for users to authenticate to a [tailnet][docs-tailnet]. Examples of [identity providers][docs-sso-providers] include Google, Okta, and Microsoft. Tailscale is not an identity provider but relies other identity providers for authentication.
