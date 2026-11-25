---
title: "Share your machines with other users"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/sharing.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Share your machines with other users."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-sharing-2.md
---

# Share your machines with other users

> Source: https://tailscale.com/docs/features/sharing.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Share your machines with other users.

Last validated Jan 5, 2026

> Note: Link-based sharing is currently in beta.

> Note: Sharing is available for [all plans](https://tailscale.com/pricing).

You can share access to specific machines with people outside your Tailscale network (known as a tailnet) without exposing them to the public internet. Sharing gives the recipient access to only the shared machine in your tailnet, and nothing else.

Users in your tailnet can access all machines as governed by [access control policies][docs-access-control]; sharing a machine is only required for allowing external users to access a machine.

Sharing respects the access control policies and [MagicDNS][ar-sharing-magic-dns] settings of both your tailnet and the recipient's tailnet. Sharing strips [tags][docs-tags], [groups][docs-policy-syntax-groups], and [subnet][ar-sharing-subnets] information from the recipient tailnet. A shared machine is visible only to the individual recipient user—it is not visible to the recipient user's entire tailnet.

## Ways to share resources

Tailscale supports two ways to share resources outside your tailnet:

* Link-based node sharing lets you share an individual machine with a specific Tailscale user on another tailnet. The user accepts an invitation to access the shared machine. The rest of this topic describes how to use link-based node sharing.
* [Declarative node sharing][docs-declarative-node-sharing] lets you share resources between trusted tailnets using policy instead of individual share invitations. Declarative node sharing is currently in alpha.

## Share a machine with another user

You need to be an [Owner, Admin, or IT admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) of a tailnet to share a machine.

To share a machine:

1. Open the [Machines](https://console.tailscale.com/admin/machines) page of the admin console and find the machine you'd like to share.
2. Send invites [by email][ar-share-by-email] or [manually by using links][ar-share-by-link].
3. [Wait for the recipient to accept][ar-wait-for-receipt].

After the recipient accepts the invite, they can access the shared machine from their Tailscale clients and admin console, as if it was on their own tailnet. For example, the macOS app will display it in the menu bar, and Linux apps will find it from tailscale status.

Notes about shared machines:

* Tailscale [quarantines][ar-quarantine] shared machines by default. A shared machine can receive incoming connections (from the other user's tailnet) but cannot start connections. This means users can accept shares without exposing their tailnet to risks.
* As of Tailscale v1.4, shared machines appear in the other tailnet as the sharer, not the owner of the machine. If Ross shares his co-worker Dave's machine to another tailnet, it will appear to be owned by Ross in the new tailnet.
* The IPv4 address of a shared machine in the recipient's tailnet will typically be the same as its IPv4 address in the sharer's tailnet. However, if that address is unavailable in the recipient's tailnet at the time the share is accepted (because another resource in the recipient's tailnet is using the address), then a different address will be assigned for the shared machine in the recipient's tailnet.
* Unused invite links expire after 30 days.

> Warning:
>
> A machine cannot be shared with a tag or accessed by tagged machines on another tailnet, as only users can accept machine shares.

## Share using email

When you send invites by email, each specified recipient receives a single-use invite link to your machine. The recipient does not need to have a Tailscale account with the same email address. They can log in and accept the share from any Tailscale account.

1. Select the  menu, then select Share to open the Share dialog.
2. Select the Share by email tab.
3. Add the email address for each user that you want to send invite links.
4. Select Share to send email invitations to each listed email address.
