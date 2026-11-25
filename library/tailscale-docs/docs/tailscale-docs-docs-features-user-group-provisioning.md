---
title: "User & group provisioning"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/user-group-provisioning.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use User & group provisioning."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-user-group-provisioning-2.md
---

# User & group provisioning

> Source: https://tailscale.com/docs/features/user-group-provisioning.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User & group provisioning.

Last validated Dec 8, 2025

> Note: This feature is available for [the Standard, Premium, and Enterprise plans](https://tailscale.com/pricing).

Tailscale supports [System for Cross-domain Identity Management][ln-what-is-scim] (SCIM) to integrate with several identity providers, as described in the following topics:

* [User & group provisioning for Google Workspace][docs-sso-google-sync]
* [User & group provisioning for Microsoft Entra ID][docs-sso-entra-id-scim]
* [User & group provisioning for Okta][docs-sso-okta-scim]

## Impact of enabling SCIM in a tailnet that already has users

When you enable SCIM, if you already had any users from your identity provider using Tailscale, the users stay in Tailscale. You can review these users when you enable SCIM in your identity provider, such as Okta or Microsoft Entra ID, and decide what action to take for them.

## SSO and SCIM considerations

If you are *using the same app for single sign-on (SSO) and SCIM* (that is, you're not using a custom Microsoft Entra ID app), users can sign up for Tailscale only if they are allowed to by the identity provider (if they have the app assigned).

If you are using different apps for SSO and SCIM, we recommend you use
[user approval][docs-user-approval] to restrict which users are authorized to join your tailnet.

## Inviting users

* You can still [invite users][docs-invite-team-members] from other domains and identity providers. You need to be an [Owner, Admin, or IT admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) to invite users.

## Syncing a user suspension

When syncing a user suspension:

* For Okta, if you deactivate a user in Okta they are suspended in Tailscale. If you suspend a user in Okta, nothing happens in Tailscale—only deactivation.
* For Microsoft Entra ID, if you delete (soft delete) the user in Microsoft Entra ID they are suspended in Tailscale.
* For Google Workspace, if you suspend a user, they are suspended in Tailscale.

## Syncing a user deletion

When syncing a user deletion:

* For Okta, you cannot sync deletions from Okta to Tailscale.

* For Microsoft Entra ID, when you delete a user, they are first soft deleted (suspended in Tailscale), then 30 days later they are hard deleted (deleted in Tailscale).

* For Google Workspace, if you delete a user, they are deleted in Tailscale. When you recreate a previously deleted user in Google Workspace, Tailscale treats them as a new user.

You can also manually delete users from your tailnet, including users created before enabling provisioning, synced users who have been suspended in Tailscale, and users from other domains. You cannot manually delete users who are being synced, as they will get recreated at the next sync.

## Syncing group membership

Tailscale syncs group membership from SCIM-integrated identity providers to Tailscale. You can use the same
human-readable group names you have in a SCIM-integrated identity provider to refer to groups in your
[access control policies][docs-access-control]. For example, if Alice and Bob are in the "security-team" group in a SCIM-integrated
identity provider, then the [access rule][docs-policy-syntax-acls] can refer to the "security-team" group:

```json
{
  "grants": [
    {
      "src": ["group:security-team@example.com"],
      "dst": ["tag:logging"],
      "ip": ["*"]
    }
  ],
  "tagOwners": {
    "tag:logging": ["group:security-team@example.com"]
  }
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

When someone's role changes, instead of updating their permissions in every application you manage, you
can instead make a single change in the SCIM-integrated identity provider, to update what applications
they should have access to, and with which permissions.

> Note:
>
> Synced groups cannot be used to assign [user roles][docs-user-roles].
