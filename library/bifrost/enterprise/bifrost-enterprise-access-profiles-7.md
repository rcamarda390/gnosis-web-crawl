---
title: "Access Profiles: Schedule automatic key rotation"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/access-profiles.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Access Profiles: Schedule automatic key rotation."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-6.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-8.md
---

# Access Profiles

> Source: https://docs.getbifrost.ai/enterprise/access-profiles.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Access Profiles: Schedule automatic key rotation.

## Schedule automatic key rotation

Under Automatic key rotation, pick Every 7 / 30 / 90 days or Custom (a whole number of days or hours, from 1h to 365d). Optionally set First rotation; leave it empty to start one interval from now. Choose Off to stop.

Automatic key rotation settings in the access profile form

## Configure MCP tool access

Access Profiles MCP configuration

* Virtual MCPs - Grant existing [Virtual MCPs](by-subject/bifrost/enterprise/bifrost-enterprise-virtual-mcps.md).
* MCP Servers - Granting a server grants all of its tools.
* Individual Tool Overrides - Include or exclude specific tools.

> [!WARNING]
>
> If you grant a whole MCP server and also add an exclude override for the same server, the form shows a conflict and won't save. A key can
> only carry a list of allowed tools per server; "everything except X" can't be represented. List the tools you want instead.

## Configure relay access

Relays picker in the access profile form with two granted relays

Under Relays, pick each [relay](by-subject/bifrost/relays/bifrost-relays-overview.md) that holders of the profile may call at /relay/<name>/..., then keep All routes or pick only the [routes](by-subject/bifrost/relays/bifrost-relays-routes.md) they may call. A profile with no relays allows none. Each call's cost is charged to the profile's budgets, like model usage — unless the call is scoped to an Enterprise [project](by-subject/bifrost/enterprise/bifrost-enterprise-projects.md) with accounting_mode: project_only, in which case the project's budget answers for the call and the profile's budgets are not touched.

A virtual key governed by the profile takes its relays from here, so the key's own relay grants are not used. A call the profile does not allow is refused with 403, naming the profile: Relay 'web-search' is not allowed for access profile 'contractors'.

Through the API, relay_configs on [Update access profile](https://docs.getbifrost.ai/api-reference/access-profiles/update-access-profile.md) replaces the list; leave it out to keep the current access, or send [] to remove it all. Each entry names a relay and its routes, which work as on a [virtual key](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md): ["*"] for every route, route IDs for only those, and omitted or [] for none. To push a change to the users' copies, include relay_configs in the propagation fields. See relay\_configs in config.json and Helm.

relay_grants is deprecated but still accepted: each relay it names is granted on every route, and it is ignored when relay_configs is also sent. Responses still list relay_grants, with only the relays the profile allows on every route.

## Assign the profile to users

Click Create, then assign the profile in any of these ways. A user can hold profiles from all of them at once.

* To a role - From Governance → Roles & Permissions, open the role and click Attach Access Profile. Choose Set as default for new users and/or Apply to existing users with this role.
* To one user - Open the user from Governance → Users, go to the Access Profiles tab, and add it.
* From your identity provider - Add an access profile mapping in User Provisioning. See [Access profile mappings](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md).

Attaching an access profile to a role

## Attach the profile to a team, business unit, or customer

1. Open Governance → Teams, Business Units, or Customers, and click the entity to open its detail sheet.
2. In the Access Profile field at the top of the sheet:
   * If it shows No access profile attached, click Attach, pick the profile, and confirm.
   * If it shows Uses legacy budgets and rate limits, click Migrate to access profile (see below).
3. Once attached, the field shows the profile with View access profile and Detach actions.

To switch an entity to a different profile, detach the current one first.

You need Update permission on the entity and View on Access Profiles to attach, and Create on Access Profiles to migrate.
