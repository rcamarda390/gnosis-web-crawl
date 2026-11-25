---
title: "User roles"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/user-roles.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use User roles."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles-2.md
---

# User roles

> Source: https://tailscale.com/docs/reference/user-roles.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User roles.

Last validated Dec 4, 2025

User roles are Identity & Access Management (IAM) roles used to restrict access to the admin console.

> Note: User roles are available for [all plans](https://tailscale.com/pricing).

Some roles are available only for specific plans, which is noted in the role documentation.

To understand and restrict which users and devices can communicate in your tailnet, refer to [access control policies][docs-access-control].

## Managing roles

You can [add][docs-invite-team-members] or [remove][docs-remove-team-members] users and [change their roles][docs-changing-user-roles] in the  [Users](https://console.tailscale.com/admin/users) page of the admin console.

A user cannot modify their own role, except to transfer the Owner role to another user.

## User role categories

To delineate which user roles are available by [pricing plan][co-pricing], roles are categorized as Basic or Advanced.

### Basic roles

Basic roles are available for all pricing plans. The following roles are in the Basic category:

* [Owner][ar-owner]
* [Admin][ar-admin]
* [Member][ar-member]

### Advanced roles

Advanced roles are available for the Standard, Premium, and Enterprise pricing plans. The following roles are in the Advanced category:

* [Billing admin][ar-billing-admin]
* [IT admin][ar-it-admin]
* [Network admin][ar-network-admin]
* [Auditor][ar-auditor]

## Owner

An Owner is the owner of the Tailscale account for your organization. This individual can access all information about your Tailscale account, including pricing plan and billing information.

An Owner can transfer their ownership to another user in the [Users](https://console.tailscale.com/admin/users) page of the admin console, subject to [limitations][docs-changing-user-roles-limitations-when-changing-owners]. For an Owner's account to be deleted, the Owner role must first be transferred to another user.

A Tailscale organization must have an Owner. There can only be one Owner.

If you haven't modified this, the Owner is likely the first user who installed Tailscale. You can identify the Owner by their role on the Users tab of the admin console.

> Note:
>
> If you don't have access to the admin console to identify the Owner, or have lost access to the Owner account, [contact us][co-contact-support] for help.

## Admin

An Admin is an administrator of the Tailscale account for your organization. They can perform any action in the [admin console](https://console.tailscale.com/admin), including inviting or removing users, modifying access control policies, approving machines, enabling or disabling features, and modifying pricing plan and billing information.

There can be multiple Admins.

## Network admin

> Note: This role is available for [the Standard, Premium, and Enterprise plans](https://tailscale.com/pricing).

A Network admin is an administrator of the Tailscale account for your organization, who can only manage your network configuration. They can modify the tailnet policy file, and modify DNS, subnets, and other networking settings. They can read but not modify user and device information (even for their own devices), and general settings. They cannot access or change the pricing plan or billing information.

In a larger organization, use this role for the Networking team, to manage your network topology including DNS and subnets.
