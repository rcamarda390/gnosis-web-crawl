---
title: "User roles: Permissions managed by tailnet policy file"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/user-roles.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use User roles: Permissions managed by tailnet policy file."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles-2.md
---

# User roles

> Source: https://tailscale.com/docs/reference/user-roles.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User roles: Permissions managed by tailnet policy file.

## Permissions managed by tailnet policy file

Permissions for communicating within a network, and for running certain commands on devices, are set by the [tailnet policy file][docs-tailnet-policy-file]:

* Access to a machine
* Ability to set a tag ([tag owner][docs-policy-syntax-tag-owners])
* Ability to self-approve a route or exit node ([auto approver][docs-policy-syntax-autoapprovers])

[ar-admin]: #admin

[ar-auditor]: #auditor

[ar-billing-admin]: #billing-admin

[ar-it-admin]: #it-admin

[ar-member]: #member

[ar-network-admin]: #network-admin

[ar-owner]: #owner

[co-contact-support]: /contact/support

[co-pricing]: /pricing

[docs-access-control]: /docs/features/access-control/acls

[docs-policy-syntax-autoapprovers]: /docs/reference/syntax/policy-file#autoapprovers

[docs-policy-syntax-tag-owners]: /docs/reference/syntax/policy-file#tag-owners

[docs-billing-information-billing-email]: /docs/account/billing/modify-billing#change-the-billing-email-address

[docs-changing-user-roles-limitations-when-changing-owners]: /docs/features/sharing/how-to/change-role#limitations-when-changing-owner

[docs-changing-user-roles]: /docs/features/sharing/how-to/change-role

[docs-invite-team-members]: /docs/features/sharing/how-to/invite-team-members

[docs-remove-team-members]: /docs/features/sharing/how-to/remove-team-members

[docs-sharing]: /docs/features/sharing

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file
