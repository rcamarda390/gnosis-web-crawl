---
title: "Tailscale identity: Switching between tailnets"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailscale-identity.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale identity: Switching between tailnets."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-identity.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-identity-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-identity-6.md
---

# Tailscale identity

> Source: https://tailscale.com/docs/concepts/tailscale-identity.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale identity: Switching between tailnets.

## Switching between tailnets

In this example, Amelie has approval to join both the yak-bebop tailnet and the cat-crocodile tailnet. Amelie has already installed the Tailscale client on the device named Amelie-workstation but has not authenticated yet. Because Tailscale knows this device through its machine key, it doesn't matter what the device name is. When Amelie logs in as Amelie@example.com, Amelie is prompted to choose between tailnet yak-bebop and tailnet cat-crocodile. If Amelie chooses the tailnet yak-bebop and successfully authenticates, the device is connected to the yak-bebop tailnet. Similarly, if Amelie chooses the tailnet cat-crocodile, the device is connected to the cat-crocodile tailnet. The device, now authenticated for the Amelie@example.com email address and tied to the machine key on Amelie-workstation, can connect to other devices in the selected tailnet.

If the tailnet that Amelie chooses requires [device approval][docs-device-approval], Tailscale won't distribute the new node's public key, nor share public keys from other devices to the new node, until a yak-bebop network administrator [provides approval][docs-device-approval-approve] for the new node.

Amelie can continue to choose which tailnet they want to use on the Amelie-workstation laptop. The Tailscale client knows which tailnet the node is in, and a node can connect to only a single tailnet at any given time. When switching between tailnets, Tailscale will use the appropriate node key for the selected tailnet.

After the initial node creation, the Tailscale client will re-use the associated node key for connections, until the user re-authenticates. Re-authentication results in a new node public/private key pair.

## Using different user accounts

In this example, Amelie has a personal email account and a work email account, and uses the same laptop to log in to Tailscale. Note that Tailscale permits only one user account at a time to log in to Tailscale on the laptop.

When Amelie logs in to Tailscale by using the personal email account, the resulting node is in the tailnet associated with the personal email account, with no knowledge of the tailnet associated with the work email account. Similarly, when Amelie logs in to Tailscale by using the work email account, the resulting node is in the tailnet associated with the work email account, with no knowledge of the tailnet associated with the personal email account.

[ar-how-connections-are-secured]: #how-connections-are-secured

[bl-how-tailscale-works-control]: /blog/how-tailscale-works#the-control-plane-key-exchange-and-coordination

[bl-tailscale-key-management]: /blog/tailscale-key-management

[docs-access-control]: /docs/features/access-control

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-device-approval-approve]: /docs/features/access-control/device-management/device-approval#approve-devices-from-the-admin-console

[docs-device-approval]: /docs/features/access-control/device-management/device-approval

[docs-grants-app-capabilities]: /docs/features/access-control/grants/grants-app-capabilities

[docs-grants]: /docs/features/access-control/grants

[docs-ip-and-dns-addresses]: /docs/concepts/ip-and-dns-addresses

[docs-oauth-client]: /docs/features/oauth-clients

[docs-serve-app-capabilities-headers]: /docs/features/tailscale-serve#app-capabilities-header

[docs-serve-identity-headers]: /docs/features/tailscale-serve#identity-headers

[docs-serve]: /docs/features/tailscale-serve

[docs-sso-custom-oidc]: /docs/integrations/identity/custom-oidc

[docs-sso-providers-native]: /docs/integrations/identity#supported-native-identity-providers

[docs-tags]: /docs/features/tags

[docs-tailnet policy file]: /docs/features/tailnet-policy-file
