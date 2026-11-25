---
title: "Tailscale encryption: Encryption across Tailscale"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailscale-encryption.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale encryption: Encryption across Tailscale."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-encryption.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-encryption-3.md
---

# Tailscale encryption

> Source: https://tailscale.com/docs/concepts/tailscale-encryption.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale encryption: Encryption across Tailscale.

## Encryption across Tailscale

Tailscale also uses encryption for authentication, [secure node state storage][ar-secure-node-state-storage], [certificates][ar-device-certificates], and features like the [logging system][ar-log-system] and [Tailnet Lock][ar-tailnet-lock].

### Secure node state storage

Tailscale devices can be configured to [secure node state storage][docs-secure-node-state-storage] by using encryption.

### Device TLS certificates

Tailscale assists you with provisioning [TLS certificates][docs-device-certs] from [Let's Encrypt][xt-lets-encrypt] using hostnames within your [tailnet's MagicDNS domain][docs-tailnet-name-tailnet-dns-name]. These certificates ensure only authorized devices in your tailnet can present valid service identities for MagicDNS hostnames.

For example, a service advertising itself at app.example-tailnet.ts.net can only present a valid TLS certificate if it's an authorized device in your tailnet.

### Tailnet Lock

The [Tailnet Lock][docs-tailnet-lock] feature uses ED25519 signatures for authentication. While this feature doesn't involve encryption directly, it ensures that only devices authorized by designated approvers (which are not under Tailscale's control) can communicate with devices in your tailnet.

### Log system

All Tailscale [log data][docs-log-mesh-traffic] is sent over TLS without additional authentication or encryption.

## TLS and cryptography

Tailscale's [TLS (Transport Layer Security)][xt-transport-layer-security] implementation builds upon the Go [crypto/tls][xt-go-crypto-tls] package, requiring a minimum of TLS 1.2 while supporting TLS 1.3. The system uses the default cipher suite selection from the Go implementation, which includes ECDHE for [forward secrecy][xt-perfect-forward-secrecy] and AEAD schemes. The AEAD implementation can dynamically choose between AES-128-GCM or ChaCha20-Poly1305 based on the availability of hardware acceleration for AES operations.

## Compliance

Tailscale's cryptographic implementations are not [FIPS][xt-federal-information-processing-standards] compliant, and several of the primitive choices (including Curve25519, [XSalsa20][xt-salsa20], ChaCha20-Poly1305, and the Noise and WireGuard protocols) cannot be made compliant under current FIPS standards. While these implementations have been reviewed by cryptographers and are considered secure⎯in many cases, providing superior security to FIPS-approved alternatives⎯this might be a consideration for organizations requiring FIPS compliance. For more information, refer to [Tailscale FedRAMP and FIPS-140 considerations][docs-tailscale-fedramp-fips140].

[ar-control-and-data-planes]: #control-and-data-planes

[ar-control-plane]: #control-plane

[ar-data-plane]: #data-plane

[ar-device-certificates]: #device-tls-certificates

[ar-device-discovery-and-nat-traversal]: #device-discovery-and-nat-traversal

[ar-encryption-across-tailscale]: #encryption-across-tailscale

[ar-log-system]: #log-system

[ar-secure-node-state-storage]: #secure-node-state-storage

[ar-tailnet-lock]: #tailnet-lock

[bl-how-nat-traversal-works]: /blog/how-nat-traversal-works

[bl-how-tailscale-works]: /blog/how-tailscale-works

[docs-connection-types-direct-connections]: /docs/reference/connection-types#direct-connections

[docs-connection-types-relayed-connections]: /docs/reference/connection-types#relayed-connections

[docs-control-data-planes]: /docs/concepts/control-data-planes

[docs-derp-servers]: /docs/reference/derp-servers

[docs-device-certs]: /docs/how-to/set-up-https-certificates#provision-tls-certificates-for-your-devices

[docs-log-mesh-traffic]: /docs/features/logging

[docs-secure-node-state-storage]: /docs/features/secure-node-state-storage

[docs-tailnet-lock]: /docs/features/tailnet-lock

[docs-tailnet-name-tailnet-dns-name]: /docs/concepts/tailnet-name#tailnet-dns-name

[docs-tailnet]: /docs/concepts/tailnet
