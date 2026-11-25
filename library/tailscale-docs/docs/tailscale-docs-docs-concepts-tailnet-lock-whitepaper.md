---
title: "Tailnet Lock white paper"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailnet-lock-whitepaper.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailnet Lock white paper."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-lock-whitepaper-2.md
---

# Tailnet Lock white paper

> Source: https://tailscale.com/docs/concepts/tailnet-lock-whitepaper.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailnet Lock white paper.

Last validated Jan 5, 2026

## Abstract

Modern VPNs have made a lot of progress, when compared to legacy VPNs, in reducing the attack surface of the network. Adopting principles of zero trust, using modern cryptography for end-to-end encryption, and facilitating direct peer-to-peer connections also mean that VPN providers can no longer intercept unencrypted data plane traffic. While this architecture establishes secure and independent connections outside the VPN's control plane, the control plane is still necessary to exchange keys between users and endpoints — which means that a compromised control plane could read or write traffic by distributing attacker-generated keys.

To address this latent vulnerability, Tailscale has implemented a [Tailnet Lock][docs-tailnet-lock] — a novel mechanism to prevent a compromised control plane from inserting itself into a network. Tailnet Lock adds another layer of security, requiring a user-controlled cryptographic signature for all WireGuard® node keys distributed by Tailscale's coordination server.

Each tailnet has a locally-managed key authority, which keeps track of permitted signing keys and processes validly signed requests to make changes. Signing keys are verified by the locally-managed key authority, and are never seen or stored by the control plane. This means the control plane cannot change or disable the set of permitted signing keys to insert a new node into a network without being detected.

## Introduction

To transfer data between two nodes in a Tailscale network (a *[tailnet][docs-tailnet]*), the Tailscale client establishes a [WireGuard®][xt-wireguard] session (tunnel) between the two nodes, over which private network traffic traverses. These sessions are authenticated and subsequently encrypted based on the node's key pair — an X25519 public key which is unique for each node and used to establish these data connections. Connections between nodes are peer-to-peer (the *data plane*), and are distinct from the key distribution and settings for a tailnet, which are managed by Tailscale's coordination server (the *control plane*).

To establish these sessions, the data plane needs information about peer nodes in the tailnet. This includes information like the IP addresses the node can be contacted on, packet filtering rules applied to traffic originating from the node, and the node's public key which is needed to set up an authenticated WireGuard session. Dependence on information from the control plane — and in particular other nodes' public keys — creates a need to trust the control plane. Otherwise, a compromised or malicious control plane could broadcast nodes with attacker-controlled keys, and send or receive network traffic in plaintext.
