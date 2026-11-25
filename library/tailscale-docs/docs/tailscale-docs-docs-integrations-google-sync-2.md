---
title: "User & group provisioning for Google Workspace: Force a sync"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/google-sync.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use User & group provisioning for Google Workspace: Force a sync."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-google-sync.md
---

# User & group provisioning for Google Workspace

> Source: https://tailscale.com/docs/integrations/google-sync.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User & group provisioning for Google Workspace: Force a sync.

## Force a sync

Changes to group membership and users within the Google Admin Console are synced to Tailscale every 40 minutes. You can also force a sync to Tailscale.

You need to be an [Owner, Admin, or IT admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) in Tailscale to complete these steps.

1. Open the Tailscale [User management](https://console.tailscale.com/admin/settings/user-management) page of the admin console.
2. In the Google Sync section, select the  menu and then select Force sync.

## Use groups in your tailnet policy file

You can refer to a group from Google Workspace in your [tailnet policy file][docs-tailnet-policy-file] file, with a human-readable name. For example:

```json
{
  "grants": [
    {
      "src": ["group:admins@example.com"],
      "dst": ["*"],
      "ip": ["*"]
    },
    {
      "src": ["group:employees@example.com"],
      "dst": ["autogroup:self"],
      "ip": ["*"]
    },
    {
      "src": ["group:engineering@example.com"],
      "dst": ["tag:logging"],
      "ip": ["*"]
    }
  ]
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

Groups synced from Google Workspace do not replace [groups][docs-policy-syntax-groups] in Tailscale. You can use Google Workspace group sync and also define groups in the tailnet policy file.

## Disable Google User & Group sync

You need to be an [Owner, Admin, or IT admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) in Tailscale to complete these steps.

1. Open the Tailscale [User management](https://console.tailscale.com/admin/settings/user-management) page of the admin console.
2. In the Google Sync section, select the  menu and then select Disable.
3. Follow the prompts to confirm and disable Google User & Group sync.

## Limitations

* The maximum number of groups that can be synced is 100.
* After a new group is created in Google Workspace, a Tailscale [Owner, Admin, or IT admin][docs-user-roles] must open the [Google Group Sync](https://console.tailscale.com/admin/settings/user-management) page and select the group to allow syncing of the group.
* Users that do not share the same domain as the tailnet's domain are skipped.
* Google-synced groups don't work with [Mullvad exit node][docs-mullvad-exit-nodes] access control policies.

[docs-access-control]: /docs/features/access-control

[docs-policy-syntax-groups]: /docs/reference/syntax/policy-file#groups

[docs-mullvad-exit-nodes]: /docs/features/exit-nodes/mullvad-exit-nodes

[docs-offboarding-users-offboarding-scim]: /docs/features/sharing/how-to/offboard#offboarding-when-using-user--group-provisioning-scim

[docs-tailnet-policy-file]: /docs/reference/glossary#tailnet-policy-file

[docs-user-roles]: /docs/reference/user-roles

[xt-google-api-scopes]: https://developers.google.com/terms/api-services-user-data-policy#additional_requirements_for_specific_api_scopes
