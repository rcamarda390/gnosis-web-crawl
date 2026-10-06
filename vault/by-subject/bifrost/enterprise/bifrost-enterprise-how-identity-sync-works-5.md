---
title: "How Identity Sync Works: What Bifrost stores"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use How Identity Sync Works: What Bifrost stores."
relates_to: ["bifrost-enterprise-how-identity-sync-works", "bifrost-enterprise-how-identity-sync-works-4"]
---

# How Identity Sync Works

> Source: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use How Identity Sync Works: What Bifrost stores.

## What Bifrost stores

To make the paths above concrete, here's the data Bifrost keeps for each user. You don't interact with these directly, but knowing what's stored explains the behavior.

| Record | What it holds |
| - | - |
| **User** | Identity (email, name), the assigned role, the IdP identity key that ties the user back to your provider, plus two snapshots: the **profile** (identity attributes from the IdP) and the **claim memory** (the per-attribute record of what your IdP last told us). |
| **Team membership** | One record per user↔team link, tagged with its **source** - whether it came from an attribute mapping, a SCIM group, a SCIM user attribute, or was assigned manually. The source tag is how Bifrost knows which memberships it may reconcile and which to leave alone. |
| **Business unit** | The business units a user belongs to, likewise tagged by source. |
| **Role & permissions** | The role definitions and the resource/operation permissions behind them (see [RBAC](./rbac)). |
| **Access profiles** | Reusable bundles of access, and the role→profile links that drive auto-assignment (see [Access Profiles](./access-profiles)). |
| **OIDC session** | The stored refresh token, when the session expires, and when it was last refreshed - the record the refresh and sweep paths work from. |
| **Provider config** | Your IdP connection settings and all attribute mappings, including the SCIM mode and provisioning token. |

The **source tag** on memberships is what makes coexistence safe: a manually granted team survives every automated sync, and a SCIM-pushed team is only reclaimed by OIDC under the rules described above.

***

## Related

* [User Provisioning (OIDC + SCIM)](./user-provisioning) - setup, configuration reference, and per-IdP guides
* [Role-Based Access Control](./rbac) - the permissions model behind roles
* [Access Profiles](./access-profiles) - reusable access bundles auto-assigned by role
* [Audit Logs](./audit-logs) - track authentication events and role/team changes

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
