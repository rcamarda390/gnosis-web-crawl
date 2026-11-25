---
title: "Tailnet Lock white paper: Authority update messages (AUMs) (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailnet-lock-whitepaper.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailnet Lock white paper: Authority update messages (AUMs) (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-lock-whitepaper.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-lock-whitepaper-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-lock-whitepaper-5.md
---

# Tailnet Lock white paper

> Source: https://tailscale.com/docs/concepts/tailnet-lock-whitepaper.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailnet Lock white paper: Authority update messages (AUMs) (cont. 1).

## Authority update messages (AUMs) (cont. 1)

The control plane then relays this update to all nodes in the tailnet. Each node validates the AUM and applies the update. Nodes that have processed the AUM are now at the same state of trusting the newly added TLK; and being at the same state, have the same HEAD.

#### Validation

AUMs are validated prior to being processed. Validation includes two steps: verifying that the AUM is signed, and verifying the AUM is well formed.

AUMs must be signed by an already trusted TLK, that is, a TLK trusted at the state immediately preceding the current AUM. This signature verification is done as early as possible to preclude any security-relevant bugs in later validation logic and significantly reduce the code paths available to a potential attacker, as they would need to possess a trusted TLK to proceed.

Next, AUMs are verified to be well formed. A well formed AUM is validated as unambiguously describing a change to Tailnet Lock state. The exact semantics vary depending on the type of update message (for example, enable Tailnet Lock, add key, remove key). Specific message validation rules include:

* All AUMs, except the genesis AUM, must reference the hash of a known parent AUM.
* Remove key AUMs must reference a key that is present in the key authority, and must not remove all keys from the Tailnet Lock authority.
* Add key AUMs must completely specify the public parameters of the key being added, and must not add a key which is already trusted.
* The genesis AUM must specify at least one disablement secret and at least one key, and keys or disablement secrets cannot be duplicative.

#### Processing forking updates

## Authority update messages (AUMs) (cont. 2)

The previous section [Processing incremental updates][ar-processing-incremental-updates] described a simple scenario in which a new key was added. This change is conveyed by a single AUM representing the new key, being applied to the latest state. While this is the common case, updates which build upon a much earlier update (that is, the AUM hash they reference as the previous AUM is not the head hash of the TKA) are also allowed. This mechanism enables recovery from malicious updates signed by a compromised TLK (refer to [Recovering from a Tailnet Lock key compromise][ar-tailnet-lock-compromise-recover]).

Depiction of a chain of AUMs being able to fork to multiple branches.

A chain of authority update messages can fork to form multiple branches.

When this happens, the AUMs descending from a common ancestor form multiple branches. AUMs must form a single chain of updates, so when branching occurs, one branch needs to be deterministically chosen and the remaining branches discarded. The remainder of this section describes the algorithm by which this occurs.

Each trusted TLK is assigned a weight, which is used as part of this computation.

All nodes follow the same rules to decide which branch to take. For each set of updates that form a fork:

1. Sum the weights associated with each key signing an AUM. (As mentioned earlier, weights are an integer associated with each key for the purpose of resolving forking updates.) The AUM with the greatest sum is chosen as the next update.
