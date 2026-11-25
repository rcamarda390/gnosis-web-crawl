---
title: "Tailnet Lock white paper: BLAKE2 is used for generating digests of AUMs"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailnet-lock-whitepaper.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailnet Lock white paper: BLAKE2 is used for generating digests of AUMs."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-lock-whitepaper.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-lock-whitepaper-5.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-lock-whitepaper-7.md
---

# Tailnet Lock white paper

> Source: https://tailscale.com/docs/concepts/tailnet-lock-whitepaper.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailnet Lock white paper: BLAKE2 is used for generating digests of AUMs.

## BLAKE2 is used for generating digests of AUMs

Tailnet Lock generates digests of Tailnet Lock state changes using [BLAKE2][xt-blake2]. These hashes are used to describe authority update messages (in the same manner that a commit hash in Git describes a specific change in a repository). BLAKE2 was chosen due to its status as a proven replacement for older hash functions (such as SHA1), with reasonable security properties (preimage resistance and indifferentiability) and speed.

## Ed25519 keys are used for signing operations

[Ed25519][xt-ed25519-sec-sig] is an elliptic curve signature scheme, well known for its small key size, fast signing and signature verification, and resistance to a number of potential attacks or implementation errors. Tailnet Lock keys are Ed25519 key pairs, and are used both to sign node keys and sign AUMs.

## ZIP215 semantics are used for signature validity

Existing RFCs and implementations [do not implement identical verification rules][xt-hdevalence-validation-criteria] for Ed25519 signatures, a critical property necessary to avoid divergence in distributed mechanisms such as Tailnet Lock. As such, Tailnet Lock verifies signatures using an implementation of the more tightly specified [ZIP215 rules][xt-zips-215], which is necessary to ensure consensus. Tailnet Lock signatures are not malleable.

## Argon2 is used as the disablement secret key derivation function

The KDF-derived value of a disablement secret is known to all nodes, as they must be able to validate a disablement secret. As such, the value needs to be infeasible to reverse the KDF-derivation of a disablement secret, or malevolent actors could compute the value and use it to disable Tailnet Lock.

Disablement secrets are 32 bytes of data sourced from the system CSPRNG. [Argon2][xt-gh-phc-winner-argon2] is used as the KDF due to its good preimage properties and resistance to tradeoff attacks. Given the use of 32-byte random secrets, Argon2 is likely overkill, as a single cryptographic hash like BLAKE2 would probably be sufficient. Argon2 is still helpful in case a disablement secret with low entropy is used.

## CBOR2 is used to encode signatures and update messages

While not strictly a cryptographic primitive, the choice of encoding has integral security implications and is therefore discussed here.

The main function of node key signatures and authority update messages is to carry signed data. Cryptographic signatures are over digests, so the serialized representation must be deterministic. Issues with other encodings (such as JWS/JWT, SAML, or X509) has demonstrated that even subtle behaviors (such as how you handle invalid, unsupported, or unrecognized fields, as well as invariants in subsequent re-serialization) can easily lead to security-relevant logic bugs.

[CBOR2][xt-pypi-cbor2] is one of the few encoding schemes that are appropriate for use with signatures and has security-conscious parsing and serialization rules baked into the specification. Tailnet Lock uses the CTAP2 mode, which is well understood and widely-implemented, and already proven for use in signing assertions by its use in FIDO2 devices.

## User flows within Tailnet Lock

This section walks through the user flows that occur in Tailnet Lock, and explains what happens at each step.
