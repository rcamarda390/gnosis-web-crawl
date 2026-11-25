---
title: "User roles: IT admin"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/user-roles.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use User roles: IT admin."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles-3.md
---

# User roles

> Source: https://tailscale.com/docs/reference/user-roles.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User roles: IT admin.

## IT admin

> Note: This role is available for [the Standard, Premium, and Enterprise plans](https://tailscale.com/pricing).

An IT admin is an administrator of the Tailscale account for your organization, who can only manage users and machines. They can perform actions to remove users, or approve and remove devices, and can modify general settings, like enabling certain features. They can read but not modify network information, such as the tailnet policy file and DNS configurations. They cannot accept subnet router routes. They cannot access or change the pricing plan or billing information.

In a larger organization, use this role for the IT team, to onboard and offboard users and their devices.

> Note:
>
> An IT admin can grant all roles, including roles that are more powerful than IT admin. This follows the principle of separation of duties, as *two*
> individuals must work together to elevate their access.

## Billing admin

> Note: This role is available for [the Standard, Premium, and Enterprise plans](https://tailscale.com/pricing).

A Billing admin is an administrator of the Tailscale account for your organization, who can only modify pricing plan and billing information. They can read but not modify information in the admin console, such as user and device information, network information, or general settings.

> Note:
>
> A Billing admin does not automatically receive [billing emails][docs-billing-information-billing-email].

In a larger organization, use this role for the finance or accounting team.

## Auditor

> Note: This role is available for [the Standard, Premium, and Enterprise plans](https://tailscale.com/pricing).

An Auditor is a member of the Tailscale account for your organization. They can read all configurations for your tailnet but not modify any of them.

In a larger organization, use this role for the compliance or audit team.

## Member

A Member is a user of your tailnet. They cannot access the admin console, but can connect to nodes in your tailnet as permitted by [access control policies][docs-access-control].

New users in a tailnet are Members by default.

There can be multiple Members.

> Note:
>
> If you are [sharing a node][docs-sharing] with another user, they are a Member for that node only, not the entire tailnet.

## Permissions managed by user roles

Permission

Owner

Admin

Network admin

IT admin

Billing admin

Auditor

Member

Can access the admin console
✅
✅
✅
✅
✅
✅
❌

Read tailnet policy file
✅
✅
✅
✅
✅
✅
❌

Write tailnet policy file
✅
✅
✅
❌
❌
❌
❌

Read network configurations
✅
✅
✅
✅
✅
✅
❌

Write network configurations, for example, enable MagicDNS, split DNS, make subnet, or allow a node to be an exit node, enable HTTPS
✅
✅
✅
❌
❌
❌
❌

Read feature configuration
✅
✅
✅
✅
✅
✅
❌

Write feature configuration, for example, enable Taildrop
✅
✅
❌
✅
❌
❌
❌

Configure user & group provisioning
✅
✅
❌
✅
❌
❌
❌

Read machines, for example, read machine names and status
✅
✅
✅
✅
✅
✅
❌

Write machines, for example, approve, rename, and remove machines
✅
✅
❌
✅
❌
❌
❌

Read users and user roles
✅
✅
✅
✅
✅
✅
❌

Write users and user roles, for example, remove users, approve users, make Admin
✅
✅
❌
✅
❌
❌
❌

Can generate auth keys
✅
✅
✅
✅
❌
❌
❌

Can generate API access tokens and OAuth clients
✅
✅
✅
✅
❌
❌
❌

Can share a node
✅
✅
❌
✅
❌
❌
❌

Can accept a shared node
✅
✅
❌
✅
❌
❌
❌

Can use any tag (without being tag owner)
✅
✅
✅
❌
❌
❌
❌

Read configuration audit logs
✅
✅
✅
✅
✅
✅
❌

Use Tailscale SSH Console, if allowed by tailnet policy file
✅
✅
✅
✅
❌
❌
❌

Write webhooks
✅
✅
✅
✅
❌
❌
❌

Write tailnet name
✅
✅
✅
❌
❌
❌
❌

Read payment plan
✅
✅
❌
❌
✅
❌
❌

Write payment plan
✅
✅
❌
❌
✅
❌
❌

Write billing information
✅
✅
❌
❌
✅
❌
❌
