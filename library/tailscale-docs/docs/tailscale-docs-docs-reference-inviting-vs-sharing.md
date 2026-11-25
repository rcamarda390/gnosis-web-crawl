---
title: "Inviting users vs sharing a device"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/inviting-vs-sharing.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Inviting users vs sharing a device."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-inviting-vs-sharing-2.md
---

# Inviting users vs sharing a device

> Source: https://tailscale.com/docs/reference/inviting-vs-sharing.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Inviting users vs sharing a device.

Last validated Jan 5, 2026

Tailscale offers two ways to share access to devices and services:

* [Invite someone to your Tailscale network (known as a tailnet)][ar-inviting-a-user].
* [Give someone in another tailnet access to a device within your tailnet][ar-sharing-a-device].

Both options have pros and cons, and each works best for certain scenarios. Review the following sections to understand each option.

## Inviting a user

You can share access to the devices and resources in your tailnet by [inviting another user][docs-invite-any-user]. An invited user can access any device or service in your tailnet by default. You can control what they can access using [access controls][docs-access-control]. For example, you could invite a user and restrict their access to a few devices.

When inviting someone, you must choose their [role][docs-user-roles]. The role you choose determines what they can and cannot do within your tailnet. For example, you could make them a [Member][docs-user-roles-members] and allow them to access devices and services (as specified by access controls) but not the admin console.

Inviting a user is best when you're sharing more than few devices, especially if the user needs to have access to new devices as they get added to your tailnet. Inviting a user also lets you change what they have access to over time without having to share and revoke access to individual devices each time.

The following table lists the pros and cons of inviting a user (instead of sharing a device).

| Pros                                                         | Cons                                  |
| ---------------------------------------------------------------- | ----------------------------------------- |
| User can access the entire tailnet (limited by access controls). | Increases the user count of your tailnet. |
| You can configure access control policies for the user.          |                                           |
| You can select the user's role.                                  |                                           |
| User can access devices behind [subnet routers][docs-subnets].   |                                           |
| User can use Tailscale features like [Taildrop][docs-taildrop].  |                                           |
| User can add devices to the tailnet.                             |                                           |
