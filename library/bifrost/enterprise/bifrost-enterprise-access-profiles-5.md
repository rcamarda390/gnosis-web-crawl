---
title: "Access Profiles: Lifecycle"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/access-profiles.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Access Profiles: Lifecycle."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-4.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-6.md
---

# Access Profiles

> Source: https://docs.getbifrost.ai/enterprise/access-profiles.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access Profiles: Lifecycle.

## Lifecycle

| Event | What happens |
| - | - |
| A user joins a team, business unit, or customer | They are covered by its profile, and charged against it, from their next request. Their own keys and profiles are untouched. |
| A user leaves | They stop being covered and charged immediately. |
| A user's role changes | Profiles from the old role are removed and profiles from the new role are added. Manual and IdP-granted profiles stay. |
| A user loses their last profile | Their virtual keys are removed, unless skip_access_profile_user_virtual_key_deletion is on: then they are kept as ordinary keys. |
| A profile is detached from a team, business unit, or customer | You choose: Delete virtual keys removes the entity's keys, or Preserve virtual keys keeps them stripped of the profile's access, so they only reach what a customer above still allows. Either way, the entity's profile budgets and their usage are removed, and its old legacy limits are not restored. |
| The team, business unit, or customer is deleted | Its profile copy is deleted with it. Its keys are kept but no longer owned by it. |
| A profile is edited and propagated | Every user and every entity holding it is updated. Usage is preserved unless you choose to reset it, and budget overrides are always kept. |
| A profile is deleted | Refused while any team, business unit, or customer holds it, and while any user holds a copy. Detach it first. |

## Virtual keys and profiles

A virtual key is never attached to a profile directly. Every key has at most one owner (a user, team, business unit, or customer), and it is governed by the profiles that owner holds. A key with no owner is governed only by its own settings. Change the owner's profiles, or change the key's owner, and the policy on the key changes with them.

## Keys are locked when their owner holds a profile

A key whose owner holds a profile can't be edited directly, except for its name and description. This stops a user who can edit keys from loosening their own policy. To change what the key allows, edit the owner's profile and propagate.

## Keys members create

Whether a key a user creates is governed depends on the Create Standalone permission on Virtual Keys in their [role](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md):

* With Create Standalone, a user can create ordinary keys with any policy their other permissions allow.
* Without Create Standalone, every key they create is owned by them, so it is governed by their profiles and locked. A user who holds no access profile still gets a key, with no profile governing it. A team, business unit, or customer named on the new key is ignored, so naming a team can't be used to escape their own limits.
* A key created under a team, business unit, or customer that has a profile (by a user free to create standalone keys) belongs to that entity only, so it is governed by the entity's profile.

Bifrost grants Create Standalone to every role that could already create keys, so nothing changes until you remove the permission from a role. Users without their own sign-in identity (the local admin account, raw API keys) are never governed this way.

## Governing an existing key with a profile

To put an existing key under a profile, give it an owner who holds that profile:

* For a user, assign the key to them from the key's edit sheet. It is then governed by the profiles they hold.
* For a team, business unit, or customer, open the entity's Virtual Keys tab and use Assign Existing. Bifrost confirms before the entity takes ownership of the key, and the key is unassigned from any user it was attached to, since a key can have only one owner.
