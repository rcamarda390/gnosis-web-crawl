---
title: "Access Profiles: Schedule automatic key rotation"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/access-profiles.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Access Profiles: Schedule automatic key rotation."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-6.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-8.md
---

# Access Profiles

> Source: https://docs.getbifrost.ai/enterprise/access-profiles.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access Profiles: Schedule automatic key rotation.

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

Under Relays, pick each [relay](https://docs.getbifrost.ai/relays/overview.md) that holders of the profile may call at /relay/<name>/.... A profile with no relays allows none. Each call's cost is charged to the profile's budgets, like model usage — unless the call is scoped to an Enterprise [project](by-subject/bifrost/enterprise/bifrost-enterprise-projects.md) with accounting_mode: project_only, in which case the project's budget answers for the call and the profile's budgets are not touched.

A virtual key governed by the profile takes its relays from here, so the key's own relay grants are not used. A call the profile does not allow is refused with 403, naming the profile: Relay 'web-search' is not allowed for access profile 'contractors'.

Through the API, relay_grants on [Update access profile](https://docs.getbifrost.ai/api-reference/access-profiles/update-access-profile.md) replaces the list; leave it out to keep the current grants, or send [] to remove them all. See relay\_grants in config.json and Helm.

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

## Migrate legacy budgets to a profile

Teams, business units, and customers created before access profiles may have budgets and a rate limit of their own. Migrate to access profile opens a wizard that moves the entity onto a profile:

* Choose which providers the profile allows: All providers, Specific providers, or none.
* Budgets with a matching reset window carry their current spend across, so nobody's month restarts at zero.
* Anything that can't carry across is listed before you confirm.

## See what a user is charged

Open a user and go to the Usage tab. Team, Business Unit and Customer Limits lists every group profile and legacy group limit their requests are charged against, alongside their own profiles.
