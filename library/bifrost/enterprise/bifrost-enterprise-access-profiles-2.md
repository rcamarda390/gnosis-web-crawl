---
title: "Access Profiles: How a user gets a profile"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/access-profiles.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Access Profiles: How a user gets a profile."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-3.md
---

# Access Profiles

> Source: https://docs.getbifrost.ai/enterprise/access-profiles.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access Profiles: How a user gets a profile.

## How a user gets a profile

A user can hold any number of profiles, from three sources:

| Source | How it is granted | Shown on the user as |
| - | - | - |
| Manual | An admin adds it from the user's Access Profiles tab | Manual |
| Role | The user holds a role the profile is attached to | From role |
| Access profile mapping | One of your [access profile mapping rules](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md) matches the user's IdP attributes or groups | From attributes |

Bifrost remembers where each profile came from. When the same profile comes from more than one source, a mapping wins over the role, and the role wins over a manual grant. In practice:

* Removing a role only removes the profiles that role granted. Profiles from other sources are untouched.
* If an admin assigned a profile by hand and an IdP mapping later grants the same one, the mapping takes it over. From then on it follows the IdP, and it is removed when the user stops matching the mapping.
* A profile granted by a mapping can't be detached from the user directly. Change the mapping or the user's attribute in your IdP.

## What the user gets

When a user receives a profile:

1. User copy - Bifrost copies the profile to the user, with its own budget and rate-limit counters. Each user's usage is tracked separately.
2. Virtual key - A user with no virtual key is issued one. A key is never attached to a profile directly: it belongs to the user, and is governed by every profile the user holds. That is why it keeps working as their profiles change.
3. Locked key - Only the name and description of a virtual key can be edited, so the policy can't be worked around. To change what the key allows, edit the profile.

When a user loses their last profile, their virtual keys are removed.

To manage user keys yourself, two settings under Settings > Security take each half of that lifecycle away from access profiles, separately:

* Don't Create User Virtual Keys for Access Profiles (client.skip_access_profile_user_virtual_key_creation in config.json): a user's first profile never issues a key.
* Don't Delete User Virtual Keys When Access Profiles Are Removed (client.skip_access_profile_user_virtual_key_deletion): losing the last profile never removes the user's keys. They become ordinary keys with none of the profile's providers, MCP access or agent access.

Keys the user already owns, or that you add for them, are still governed and locked by their profiles while they hold one. Deleting the user still deletes their keys.

A user with a profile but no key is still governed by the profile: requests they make through sign-in (SSO, the desktop agent, user-mode MCP) are checked against it and count toward its budgets and rate limits. The virtual key lookup for credential helpers returns only the user's own keys, and none at all for such a user; a profile holder is never handed a team's key. Turning Don't Create User Virtual Keys for Access Profiles off later doesn't issue keys to users who already hold a profile, so add those keys yourself.
