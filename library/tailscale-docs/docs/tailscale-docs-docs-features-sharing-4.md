---
title: "Share your machines with other users: Sharing and Tailnet Lock"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/sharing.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Share your machines with other users: Sharing and Tailnet Lock."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-sharing.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-sharing-3.md
---

# Share your machines with other users

> Source: https://tailscale.com/docs/features/sharing.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Share your machines with other users: Sharing and Tailnet Lock.

## Sharing and Tailnet Lock

A node shared into a tailnet with [Tailnet Lock][docs-tailnet-lock] requires a signature before it is accessible.

To share nodes out of a tailnet with Tailnet Lock, the user who accepts the share invite needs to have their nodes signed in the locked tailnet before they can access the shared node.

## Troubleshooting

If you can find a machine that was shared with you, but you can't connect to it:

* If you're trying to access the machine by [machine name][docs-machine-names] (and not [100.x.y.z][docs-100.x-addresses] address), ensure you have [MagicDNS enabled][docs-magicdns]. You can enable MagicDNS from the [DNS](https://console.tailscale.com/admin/dns) page of the admin console.
* Review your tailnet's [access control policies][docs-access-control] to check if you have any rules that might disallow access. If you don't, it's possible the tailnet that shared it with you is restricting the traffic. Ask them to review their access control policies too.

[ar-quarantine]: #quarantine

[ar-share-by-email]: #share-using-email

[ar-share-by-link]: #share-using-a-link

[ar-sharing-magic-dns]: #sharing-and-magicdns

[ar-sharing-subnets]: #sharing-and-subnets-subnet-routers

[ar-troubleshooting]: #troubleshooting

[ar-wait-for-receipt]: #wait-for-the-recipient-to-accept

[docs-100.x-addresses]: /docs/concepts/tailscale-ip-addresses

[docs-access-control]: /docs/features/access-control

[docs-declarative-node-sharing]: /docs/features/declarative-node-sharing

[docs-policy-syntax-access-rules]: /docs/reference/syntax/policy-file#acls

[docs-policy-syntax-autoapprovers]: /docs/reference/syntax/policy-file#autoapprovers

[docs-policy-syntax-groups]: /docs/reference/syntax/policy-file#groups

[docs-exit-nodes-advertise-exit-node]: /docs/features/exit-nodes/configure#advertise-a-device-as-an-exit-node

[docs-exit-nodes-allow-exit-node]: /docs/features/exit-nodes/configure#allow-the-exit-node-from-the-admin-console

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-invite-any-user]: /docs/features/sharing/how-to/invite-any-user

[docs-machine-names]: /docs/concepts/machine-names

[docs-magicdns]: /docs/features/magicdns

[docs-remove-team-members]: /docs/features/sharing/how-to/remove-team-members

[docs-subnets]: /docs/features/subnet-routers

[docs-tags]: /docs/features/tags

## Troubleshooting (cont. 1)

[docs-tailnet-lock]: /docs/features/tailnet-lock

[docs-tailnet-name]: /docs/concepts/tailnet-name
