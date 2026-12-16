---
title: "User Provisioning (OIDC + SCIM): Inbound SCIM 2.0 provisioning"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/advanced-governance.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use User Provisioning (OIDC + SCIM): Inbound SCIM 2.0 provisioning."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance-10.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance-12.md
---

# User Provisioning (OIDC + SCIM)

> Source: https://docs.getbifrost.ai/enterprise/advanced-governance.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use User Provisioning (OIDC + SCIM): Inbound SCIM 2.0 provisioning.

## Inbound SCIM 2.0 provisioning

Bifrost exposes a SCIM 2.0 endpoint that identity providers can use to push user and group changes in real time, without waiting for the next 24-hour reconciliation cycle.

### Base URL

```
https://<your-bifrost-host>/scim/v2
```

### Authentication

All SCIM requests must include a bearer token:

```
Authorization: Bearer <provisioning-token>
```

The provisioning token is generated per SCIM provider and can be rotated from the Bifrost dashboard under Governance → User Provisioning → SCIM Settings.

### How SCIM writes trigger governance updates

Every SCIM create, replace, or patch immediately re-evaluates the user's role, team, business unit, access profile, and project mappings against everything SCIM has pushed for that user. Changes are committed and broadcast to all cluster nodes before the SCIM response is returned. Group pushes with more than 500 members are applied in the background.

* Roles follow SCIM: a matching rule sets the role, replacing the user's current one. When nothing maps to a role, the role is removed.
* Teams and business units an admin assigned by hand are kept, unless SCIM grants the same one, in which case SCIM takes it over.
* Deactivation (active: false) removes the user's keys, access profiles, and memberships but keeps their stored profile, so reactivating restores them. DELETE also clears the stored profile.

See [How identity sync works](by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works.md) for the full rules.

## Bulk user provisioning

There are two ways to get users into Bifrost, depending on what your IdP supports:

Via API token (bulk import):

Providers that support a directory API (Okta, Entra, Keycloak, Zitadel, Google Workspace) allow you to preview and import users in bulk from the dashboard:

1. Go to Governance → User Provisioning → Import Users.
2. Select a filter — groups, roles, departments, or a custom query depending on provider support.
3. Click Preview to see up to 50 matching users.
4. Click Import to create them in Bifrost with role / team / BU assignments applied.

Preview of users matching an import filter

Re-running an import reconciles existing users — role and team changes in the IdP are reflected on the next import. Bulk import is unavailable while SCIM Provisioning is on; your IdP pushes users instead.

To apply edited mapping rules to existing users without re-importing, use Reconcile existing users, with a preview first. See [Applying rule changes to existing users](by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works.md).

Via SCIM push (real-time):

If the IdP supports SCIM provisioning (e.g. Okta with a SCIM app), you can configure it to push users to Bifrost automatically — no manual import needed. Users are created, updated, and deactivated in Bifrost as they change in the IdP. See the Inbound SCIM 2.0 provisioning section and your IdP's setup guide for configuration steps.
