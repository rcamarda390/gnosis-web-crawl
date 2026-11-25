---
title: "Tailnet Lock white paper: The tailnet key authority"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailnet-lock-whitepaper.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailnet Lock white paper: The tailnet key authority."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-lock-whitepaper.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-lock-whitepaper-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-lock-whitepaper-4.md
---

# Tailnet Lock white paper

> Source: https://tailscale.com/docs/concepts/tailnet-lock-whitepaper.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailnet Lock white paper: The tailnet key authority.

## The tailnet key authority

To keep track of the current set of trusted TLKs, a *tailnet key authority (TKA)* subsystem runs within each node. By knowing the current set of trusted TLKs, TKA is able to verify signatures in two situations:

1. Verifying node key signatures before adding node keys to its list of peers, and
2. Verifying signatures for requests to change the set of trusted TLKs before processing those changes.

When a node starts up, it checks if it has stored a TKA state from a previous run, that is, if Tailnet Lock has been enabled in the tailnet. If the node does have a TKA state, it computes the current set of trusted TLKs, and requires valid node key signatures on all peers to configure WireGuard sessions with them.

Depiction of the Control plane flow to each node.

The control plane relays authority update messages to each node, which verifies and processes updates to its local tailnet key authority.

While a node is running, it processes update messages relayed by the control plane in real-time, such as changes to peers and changes to the TKA. Changes to the set of trusted TLKs are sent in *authority update messages (AUMs)*. AUMs must be signed by a trusted TLK so they cannot be tampered with by a compromised control plane, and must be validated against an intensive set of validation rules before they are applied to the state machine (described in [Validation][ar-validation]).

## Authority update messages (AUMs)

The main driver of information within Tailnet Lock are authority update messages (AUMs): signed messages describing either the initial state of Tailnet Lock (the *genesis update*), or some change to a previous state (a *delta update*).

AUMs only contain information about changes to Tailnet Lock state, including enabling Tailnet Lock and adding or removing trusted TLKs. While node key signatures are also created with TLKs and distributed by the control plane, they are distinct from AUMs.

With the exception of the genesis update, all AUMs reference the hash of the previous update. This forms a chain of blocks describing a sequence of strongly ordered changes: in a way that's similar to Git and other distributed ledgers.

Depiction of the AUM process.

Each authority update message embeds the hash of the preceding authority update message. The first authority update message is the genesis update.

As each AUM embeds the hash of the preceding AUM, the hash of the latest AUM is sufficient to describe the current state (in the same manner that a commit hash is sufficient to describe the current state of a Git branch). Borrowing Git nomenclature, we say the current state of a TKA is its *HEAD* (AUM hash).

#### Processing incremental updates

When the user wishes to make changes to the parameters of Tailnet Lock, such as adding a new trusted TLK, their node generates an AUM describing the change. This AUM is signed by a trusted TLK, and encodes the HEAD of the TKA as the hash of the previous update.

Depiction of an incremental AUM encoding the HEAD of the TKA as the previous update.

An incremental authority update message encodes the HEAD of the tailnet key authority as the hash of the previous update, to build upon the latest Tailnet Lock state.
