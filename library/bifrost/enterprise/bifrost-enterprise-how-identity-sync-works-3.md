---
title: "How Identity Sync Works: When your IdP changes a role"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use How Identity Sync Works: When your IdP changes a role."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works-4.md
---

# How Identity Sync Works

> Source: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Identity Sync Works: When your IdP changes a role.

## When your IdP changes a role

A user's role always follows your IdP. Each time your IdP sends new data for a user, Bifrost works out their role again from your attribute mappings for roles, and changes or removes the current role to match. A role is never locked in once it's set.

| What your IdP sends | At sign-in | Over SCIM |
| - | - | - |
| A value that matches an attribute mapping for roles | The user gets that role, replacing their current one | The user gets that role, replacing their current one |
| The attribute, with a value that matches no attribute mapping for roles | The role is removed, and the sign-in is refused | The role is removed. In SCIM only mode, the user's sign-ins are refused until SCIM sends a value that matches. In both mode, their next sign-in decides the role from the token. |
| Nothing about the role at all (attribute left out of a refreshed token) | The role is kept | - |
| Bifrost couldn't read your roles or the user's data | Nothing changes | Nothing changes |

When a role is removed:

* Access profiles given by that role are removed.
* If the user is left with no access profile at all, their virtual keys are removed too, unless client.skip_access_profile_user_virtual_key_deletion is on: then the keys are kept as ordinary keys, without the profile's access. See [Access Profiles](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md).
* Access profiles, teams, and business units from other sources are unaffected.

## Teams and business units

### Where a membership comes from

Bifrost records where each team and business unit membership came from, and shows it on the member as Manual or Synced:

| Source | Added by | Removed by |
| - | - | - |
| Manual | An admin, in the dashboard or API | An admin. Syncs never remove it, unless your IdP takes it over (below). |
| Sign-in claims | A mapping rule matching a claim in the user's token | The next sign-in where the attribute is present and no longer matches |
| SCIM user attribute | A mapping rule matching an attribute pushed over SCIM | The next SCIM push where the attribute no longer matches. A sign-in can also remove it (below). |
| SCIM group | Your IdP adding the user to a pushed group | Your IdP removing the user from the group, or deleting the group. In both mode, a sign-in can also remove it (below). |

Things to know:

* Admins can still add members in Bifrost. A membership added in the dashboard or API is kept through every sync, so you can put people in teams and business units your IdP doesn't know about.
* Your IdP takes over a membership it also grants. If an admin adds someone to Platform and your IdP later grants Platform too, the membership becomes Synced and follows your IdP from then on, including removal.
* Sign-in can remove SCIM memberships. In both mode, a sign-in whose token sends a new value for a mapped attribute removes any SCIM membership that value no longer matches, whether it came from a SCIM user attribute or a SCIM group. In SCIM only mode, a sign-in re-applies your current rules to what SCIM last sent, so it removes SCIM user-attribute memberships only when you've changed your rules since the last push. SCIM group memberships are kept until your IdP changes them.
* Missing teams and business units are created. If a rule names a team or business unit that doesn't exist, it is created on first use.
* Removing all your team rules removes the memberships those rules created.

## Access profiles from your IdP

Access profile mapping rules add profiles. Every rule a user matches applies, and the user holds every profile they match in addition to the profiles from their role and any assigned by hand. See [Multiple profiles](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md).

* A profile the user still matches is left alone, keeping its budget and usage.
* A profile they stop matching is removed.
* If an admin assigned a profile by hand and a rule later grants it, the rule takes it over.
