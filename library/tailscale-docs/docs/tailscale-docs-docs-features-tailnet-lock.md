---
title: "Tailnet Lock"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailnet-lock.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailnet Lock."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-lock-2.md
---

# Tailnet Lock

> Source: https://tailscale.com/docs/features/tailnet-lock.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailnet Lock.

Last validated Dec 2, 2025

Tailnet Lock lets you verify that no node joins your Tailscale network (known as a tailnet) unless trusted nodes in your tailnet sign the new node. With Tailnet Lock enabled, even if Tailscale were malicious or Tailscale infrastructure hacked, attackers can't send or receive traffic in your tailnet.

> Note: Tailnet Lock is available for [the Personal and Enterprise plans](https://tailscale.com/pricing).

## What is Tailnet Lock?

Tailnet Lock lets trusted nodes in your tailnet sign and verify other nodes, meaning you don't need to trust the Tailscale [coordination server][docs-control-data-planes-coordination-server] for distributing public [node keys][bl-tailscale-key-management-node-keys] to peer nodes in your tailnet. You can control which nodes are trustworthy to sign another node's public key.

Tailscale's [control plane][docs-control-data-planes-control-plane] can add and remove nodes from a tailnet. Inherently, customers must trust Tailscale's control plane to make the right decisions about who and what can join any given tailnet. Customers sometimes consider this a vector for abuse or security threats. Tailnet Lock largely mitigates the risk of Tailscale suddenly acting like a threat vector, by enforcing that the customer must use a trusted node to sign new additions to the tailnet. Tailnet Lock follows a "Trust on first use (TOFU)" model, where customers must initially trust Tailscale's control plane, but after first use, the customer can move centers of trust into their network.

Customers could alternatively host their own trusted control plane by using [Headscale][xt-headscale]. This is however a path that removes the availability guarantees and low maintenance overhead that Tailscale's software as a service (SaaS) model provides. Customers who want to keep the center of trust on their networks while still subscribing to the benefits of a Tailscale-maintained control plane can use Tailnet Lock.

> Note:
>
> The following related video provides additional context and examples.

[Tailnet Lock | Tailscale Explained (video)](https://www.youtube.com/watch?v=G6ReHlan2EA)

## How it works

Without Tailnet Lock, when a new node joins the tailnet, the Tailscale coordination server distributes the public node key to peer nodes. If Tailscale were malicious, and stealthily inserted new nodes into your network, then Tailscale could send or receive traffic to your existing nodes in plaintext.

With Tailnet Lock, when a new node joins the tailnet, its public node key requires a signature from a Tailnet Lock key. The coordination server distributes the signed public node key to peer nodes in the tailnet. Peer nodes can then verify the signature before allowing connections. In this manner, you control which nodes are trustworthy to be in your tailnet, as well as which nodes are trustworthy to sign other nodes.

Each node has a node key, and a Tailnet Lock key:

* The [node key][bl-tailscale-key-management-node-keys] is a public/private key pair generated on a node by a Tailscale client. The coordination server ties the node key to a specific identity. The private key remains private on the node. The public key is transmitted to the coordination server.

* The Tailnet Lock key (TLK), which is also a public/private key pair. Every node generates a TLK, even if Tailnet Lock is not enabled. The private key of each TLK is stored on the node that generated it, and a copy of each trusted public TLK is stored in the [tailnet key authority][ar-tka] (TKA).

Tailnet Lock primarily consists of two components:

* Signing nodes, which are nodes that can be used to sign new nodes into the tailnet.

* The tailnet key authority, which is a storage mechanism for the available signing nodes in a tailnet. By knowing the current set of trusted TLKs, the TKA can verify signatures in two situations:

  * Verifying node key signatures before adding node keys to its list of peers.

  * Verifying signatures for requests to change the set of trusted TLKs before processing those changes.
