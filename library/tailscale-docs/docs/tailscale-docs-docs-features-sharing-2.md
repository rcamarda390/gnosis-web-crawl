---
title: "Share your machines with other users: Share using a link"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/sharing.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Share your machines with other users: Share using a link."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-sharing.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-sharing-3.md
---

# Share your machines with other users

> Source: https://tailscale.com/docs/features/sharing.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Share your machines with other users: Share using a link.

## Share using a link

For invite links you plan to share manually, you can choose to make a single-use or reusable invite link. A single-use invite link is a one-time use link. A reusable invite link can be used up to 1,000 times. Unused links expire in 30 days for both single-use and reusable invite links.

1. Select the  menu, then select Share to open the Share dialog.
2. Select Copy invite link tab.
3. (Optional): Toggle on Reusable link for a link that can be accepted more than once.
4. Select Copy share link to create the link and copy it to your clipboard.
5. Share the copied invite link to your intended recipient. Treat the invite link the way you would a password. It provides the ability to connect to a machine within your tailnet.

## Wait for the recipient to accept

A recipient needs to be an [Owner, Admin, or IT admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) of a tailnet to accept a shared machine invitation.

The recipient can visit the invite link to review your invitation. After they accept, you can find their profile picture and email address in the Share dialog. You'll also find an indicator in the Machines list on the admin console showing which machines have been shared to external users.

> Note:
>
> Unused invite links expire after 30 days.

## Revoke an invite

You need to be an [Owner, Admin, or IT admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) of a tailnet to revoke a share or share invite.

You can revoke a share or share invite from the [Machines](https://console.tailscale.com/admin/machines) page of the admin console. After you revoke an invite, the recipient user can no longer access the shared machine. To restore access, you must create a new invite and the recipient must accept that new invite.

To revoke an invite:

1. Go to the [Machines](https://console.tailscale.com/admin/machines) page of the admin console.
2. Select the Share option for the machine.
3. Select the  menu > Revoke invite.

## How sharing works

Sharing a machine exposes that machine to a user on another tailnet. Only that user is able to access your machine. It is invisible to other users on that tailnet.

In this example, only the shared machine from tailnet A and the share recipient's machines in tailnet B can talk across tailnet boundaries.

In this example, only the shared machine from tailnet A and the share recipient's machines in tailnet B can talk across tailnet boundaries.

When you accept an invite, Tailscale exposes the minimum set of information possible about your tailnet to that machine. Accepting an invite exposes:

* The email and avatar of the recipient (required to help confirm invites)
* Physical machine IPs of machines from your tailnet (required for connections)

## Quarantine

Shared machines are quarantined by default. They can respond to incoming connections from the tailnet they're shared to, but cannot start connections on their own. Quarantining helps sharing be "secure by default", since you can accept shares with no risk of exposing your tailnet.

## Sharing and MagicDNS

[MagicDNS][docs-magicdns] is a per-tailnet setting. If your tailnet has MagicDNS enabled, you can access machines over MagicDNS regardless of the other tailnet's settings.

Shared machines support MagicDNS in Tailscale v1.4 or later. Shared machines can only be reached by using their fully qualified domain name, which looks like <hostname>.<tailnet-name>.ts.net.

* <hostname> is the name of a machine.
* <tailnet-name> is the [tailnet name][docs-tailnet-name] of a tailnet.

For example, if your friend shares a machine named minecraft-server on the yak-bebop tailnet to your tailnet, you can reach it at minecraft-server.yak-bebop.ts.net. However, you can't reach it at minecraft-server from your tailnet.

> Note:
>
> Previously, you might have used a tailnet DNS name ending in .beta.tailscale.net. If so, migrate to the new tailnet DNS name that ends in .ts.net. Support for the beta.tailscale.net name ended on September 13, 2024.

These restrictions are necessary to prevent MagicDNS names from changing unexpectedly, and to support future features on top of sharing.
