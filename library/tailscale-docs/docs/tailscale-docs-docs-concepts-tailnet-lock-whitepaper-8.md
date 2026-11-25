---
title: "Tailnet Lock white paper: Recovering from a Tailnet Lock key compromise"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailnet-lock-whitepaper.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailnet Lock white paper: Recovering from a Tailnet Lock key compromise."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-lock-whitepaper.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-lock-whitepaper-7.md
---

# Tailnet Lock white paper

> Source: https://tailscale.com/docs/concepts/tailnet-lock-whitepaper.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailnet Lock white paper: Recovering from a Tailnet Lock key compromise.

## Recovering from a Tailnet Lock key compromise

If a node with a trusted TLK is compromised, the compromised key could be used to affect malicious changes to Tailnet Lock — such that an attacker could add new nodes to the tailnet, and receive or send plaintext traffic from those nodes. A competent attacker might go even further and remove all other trusted TLKs from the tailnet authority, in an attempt to gain exclusive control over the tailnet.

Recovering from this scenario involves rewriting the changelog of AUMs to erase the attacker-generated updates, and removing trust in the compromised TLKs. This can be done by first generating a draft forking update with the tailscale lock revoke-keys command, and signing the update using the revoke-keys command on enough nodes with trusted TLKs that the sum of key weights is greater than those of the key or keys compromised by the attacker.

The generated update forks the changelog to erase the attacker's changes by retroactively revoking the compromised TLKs, and any node key signatures made with those TLKs (refer to the [processing forking updates][ar-processing-forking-updates] section).

## Tailnet Lock protects against unauthorized nodes, not denial of service

Tailnet Lock aims to prevent a compromised control plane from manipulating your tailnet such as to send or receive traffic from malicious nodes. It does not prevent a compromised control plane from breaking connectivity in your network, such as by failing to distribute new node keys, or distributing an access control policy which denies access to all nodes.

To mitigate this risk, we could implement a way for nodes to share AUMs directly instead of relying on the control plane for distribution, or have nodes cache last known good netmaps for connectivity.

## Enablement is Trust on First Use (ToFU)

When Tailnet Lock is first enabled or a new node is added to the tailnet, each node relies on the initial state of Tailnet Lock sent to it from the control plane. If the control plane is compromised, a malicious initial state could be sent to each node with attacker-controlled TLKs. Similarly, if an already compromised node's TLK is trusted, the initial state sent to each node would include attacker-controlled TLKs.

To mitigate this risk, we could implement a mechanism where administrators can define the expected Tailnet Lock state, and devices will refuse to operate if the control plane attempts to provision them with an unexpected Tailnet Lock state. In the meantime, it is possible to verify the provisioned state of Tailnet Lock on each node by running the [tailscale lock status][docs-tailscale-lock-lock-status] command.

[ar-processing-forking-updates]: #processing-forking-updates

[ar-processing-incremental-updates]: #processing-incremental-updates

[ar-tailnet-lock-compromise-recover]: #recovering-from-a-tailnet-lock-key-compromise

[ar-the-tailnet-key-authority]: #the-tailnet-key-authority

[ar-validation]: #validation

[docs-cli-lock]: /docs/reference/tailscale-cli#lock

[docs-tailnet-lock]: /docs/features/tailnet-lock

[docs-tailnet]: /docs/concepts/tailnet

[docs-tailscale-lock-lock-status]: /docs/reference/tailscale-cli/lock#lock-status

[xt-blake2]: https://www.blake2.net

[xt-ed25519-sec-sig]: https://ed25519.cr.yp.to

[xt-gh-phc-winner-argon2]: https://github.com/P-H-C/phc-winner-argon2

[xt-hdevalence-validation-criteria]: https://hdevalence.ca/blog/2020-10-04-its-25519am

[xt-pypi-cbor2]: https://pypi.org/project/cbor2

[xt-wireguard]: https://www.wireguard.com

[xt-zips-215]: https://zips.z.cash/zip-0215
