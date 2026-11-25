---
title: "Tailnet Lock white paper: Enabling Tailnet Lock"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailnet-lock-whitepaper.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailnet Lock white paper: Enabling Tailnet Lock."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-lock-whitepaper.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-lock-whitepaper-6.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-lock-whitepaper-8.md
---

# Tailnet Lock white paper

> Source: https://tailscale.com/docs/concepts/tailnet-lock-whitepaper.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailnet Lock white paper: Enabling Tailnet Lock.

## Enabling Tailnet Lock

When an administrator wishes to enable Tailnet Lock, they go through the enablement flow on one of their nodes (with the [tailscale lock init][docs-cli-lock] command). As part of this process, the admin enumerates the set of TLKs they wish to trust, as well as the number of disablement secrets they would like to generate.

The node then performs a number of steps:

1. The node first generates and displays the specified number of disablement secrets. These are secrets, so they will not be stored or shown again — the administrator must make careful note of the disablement secret values.
2. The node generates an AUM to describe the new (enabled) state of Tailnet Lock. This message is signed by the node's own TLK, and describes all the initial parameters of Tailnet Lock, including the set of initially trusted TLKs and values needed for disablement.
3. The node receives a list of all node keys in the tailnet from the control plane, which it then signs using its TLK. This is done so that when Tailnet Lock is enabled, all existing nodes have a valid node key signature and connectivity is not lost.
4. Lastly, the initial AUM and the initial list of node key signatures are transmitted to the control plane for distribution.

The control plane then distributes the initial AUM and node key signatures to all nodes in the tailnet. Each node receives the AUM, uses it to bootstrap the initial state of its TKA, and then begins to enforce node key signatures for any new nodes added to the tailnet.

## Signing node keys for new nodes

When a new node is added to a locked tailnet, it will lack a node key signature and hence other nodes in the tailnet will not communicate with it, that is, it is *locked out*. An administrator can sign the new node's node key with a trusted TLK (using the tailscale lock sign command) to allow it to make connections within the tailnet. This signature is then transmitted to the control plane and distributed to all nodes in the tailnet.

Depiction of a new node being added to the tailnet.

When a new node is added to the tailnet, it is signed by a trusted Tailnet Lock key, then distributed to peer nodes, which can verify the signature before allowing connections.

## Disabling Tailnet Lock

When an administrator wishes to disable Tailnet Lock, they provide a valid disablement secret and perform the disablement flow on one of their nodes (with the tailscale lock disable command).

The node is able to verify the correctness of the disablement secret by comparing the KDF of the provided secret to stored values in the TKA. If correct, the node transmits the secret for distribution to all nodes.

Upon receiving the disablement secret, all nodes perform the same check, comparing the KDF of the disablement secret to a stored KDF value in their TKA. If a value matches, the node disables its TKA locally and reverts to an unlocked state.

## Changing trusted Tailnet Lock keys

The set of trusted TLKs (signing keys) can be changed on any node with a current trusted TLK. Any such change (adding, removing, or changing parameters of a trusted TLK) follows the same flow:

1. The node generates and signs an AUM, which encodes details about the change. For instance, the process for adding a new trusted TLK would generate an AddKey AUM, which would encode the details of the new trusted TLK.
2. The generated and signed AUM is transmitted to the control plane for distribution. The control plane transmits the AUM to nodes in the tailnet.
3. Each node receives the AUM from the control plane, verifies its signature, performs validation of the update, and applies the change to its local tailnet key authority.

Depiction of a new node being signed and distributed.

Before a new trusted Tailnet Lock key is added, it must be signed by an existing trusted Tailnet Lock key. The coordination server distributes the new key to all nodes in the tailnet, which can verify the signature before trusting it.
