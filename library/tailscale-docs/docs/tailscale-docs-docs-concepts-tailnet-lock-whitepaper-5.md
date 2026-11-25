---
title: "Tailnet Lock white paper: Authority update messages (AUMs) (cont. 3)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailnet-lock-whitepaper.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailnet Lock white paper: Authority update messages (AUMs) (cont. 3)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-lock-whitepaper.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-lock-whitepaper-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-lock-whitepaper-6.md
---

# Tailnet Lock white paper

> Source: https://tailscale.com/docs/concepts/tailnet-lock-whitepaper.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailnet Lock white paper: Authority update messages (AUMs) (cont. 3).

## Authority update messages (AUMs) (cont. 3)

   > For example, if there are two AUMs, AUM A and AUM B, with the same parent AUM hash, both are candidates to be the next AUM processed. If AUM A has two signatures, where the key weight of the key associated with each signature is 1 and 3 respectively, then the sum of key weights for AUM A is 4. If AUM B only has a single signature, and the weight of the key associated with that signature is 1, then the sum of key weights for AUM B is 1. In this case, AUM A would be chosen as the next AUM because it has a higher combined key weight: 4 is greater than 1.

   If the key weight sums are equal, the algorithm applies the next rule.

2. Prefer AUMs that describe the removal of keys.

   > For example, if two candidate AUMs A and B have message types AddKey and RemoveKey respectively, then AUM B would be chosen as the next AUM because it contains the message type RemoveKey.

   If neither or both AUMs are of type RemoveKey, the algorithm applies the final rule.

3. Finally, choose the AUM whose hash is lower when expressed as an integer.

   Given the properties of our digest function BLAKE2, comparing the hashes of forking AUMs is a complete and deterministic tiebreaker, which means all nodes choose the same AUM to process.

Each node iteratively 'walks' the chain of updates, deciding at each update in the chain which branch to take based on the above rules (and ignoring the other branches). This process repeats until there are no known AUMs whose parent AUM hash matches that of the previous AUM applied; this occurs when we've reached the end of the chain and are up to date.

## Disablement secrets

Disabling Tailnet Lock must require authorization — if the disablement procedure lacked authorization checks, a compromised control plane could trivially disable Tailnet Lock (and all its protections) to attack a tailnet. To avoid this, the use of a *disablement secret* is required to globally disable Tailnet Lock.

Disablement secrets are long passwords generated during the process of enabling Tailnet Lock. Multiple disablement secrets can be generated. Argon2 is used as a key derivation function (KDF).

The derived value of each disablement secret is stored by each node's TKA, and hence known by every node in a tailnet. By virtue of being stored as a derived value, the secret itself remains confidential until use — so each node can validate and process a disablement secret, without needing to know the secret itself.

When a disablement secret is used, the secret is made public and distributed to all nodes in the tailnet. Each node can then verify the authenticity of the disablement operation by computing the KDF of the secret, and comparing it to the stored KDF values in their TKA. If they match, the node can be sure the disablement is authentic and then disable Tailnet Lock locally.

## Lock state ID

When Tailnet Lock is first enabled, a randomly-generated nonce is stored in the Tailnet Lock state. This nonce is static for the tailnet and is known to both the coordination server and all nodes within the tailnet, but is not discoverable to shared nodes or any observer.

This state ID is used as the HMAC key when creating and validating application deep link URLs which power the Sign node button on the admin console. In addition to requiring confirmation of the action at the link, this mechanism helps ensure that someone outside the tailnet cannot generate a deep link URL or QR code and use it to phish someone within the tailnet.

## Cryptography

This section gives an overview of the cryptography used in Tailnet Lock, and why it was chosen.

In designing Tailnet Lock, we wanted to use modern, stable cryptography. To that end, we chose to use the following primitives.
