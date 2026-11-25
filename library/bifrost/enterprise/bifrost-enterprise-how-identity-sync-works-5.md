---
title: "How Identity Sync Works: Switching modes"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use How Identity Sync Works: Switching modes."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works-4.md
---

# How Identity Sync Works

> Source: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Identity Sync Works: Switching modes.

## Switching modes

| From → to | What to expect |
| - | - |
| SCIM Provisioning off → SCIM Provisioning on | Background sync and dashboard imports stop. Your IdP's next push takes over memberships that came from sign-in. |
| Both → SCIM only | Sign-in stops reading the token's claims and re-applies your mapping rules to what SCIM last sent. Users created at sign-in can still sign in if what SCIM knows about them resolves a role. New users must be pushed first. |
| SCIM only → both | Sign-in drives access again. Users SCIM deactivated can be restored by signing in with a valid role. |

A reconcile running when the mode changes stops, and should be run again.

> [!WARNING]
>
> Switching from both to SCIM only assumes your sign-in token and SCIM have been sending the same attributes and groups,
> with the same values, from the start. Bifrost doesn't merge the two: it stores the attributes from sign-in claims and overwrites
> them with the ones SCIM pushes. After the switch, roles, teams, and business units come only from that stored SCIM data. A user
> whose role came from a token claim that SCIM never sent is refused at their next sign-in, until SCIM sends a value that matches.
> Check that both carry the same data before you switch.

## Troubleshooting

| Symptom | What to check |
| - | - |
| "Access denied" at sign-in | The user's token has no role attribute, or its value matches no attribute mapping for roles. Check the Sign-in refused notification and your attribute mappings for roles. |
| "Provisioning is managed by SCIM" | SCIM-only mode is on and your IdP hasn't pushed this user yet. Assign them to the Bifrost app in your IdP. |
| A user's role changed or was removed | Roles follow your IdP. Check what your IdP sends for the user, and which of your attribute mappings for roles it matches. |
| A user kept access after leaving a group | With SCIM Provisioning off, removal happens at their next sign-in or session refresh, or at the next background sync. With SCIM Provisioning on, check your IdP pushes group removals. |
| A team appeared that nobody created | A mapping rule named a team that didn't exist, so it was created. |
| Bulk import or Sync users is unavailable | SCIM Provisioning is on. Your IdP pushes users instead. |

## Related

* [User Provisioning (OIDC + SCIM)](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md) - Setup, mapping rules, and per-IdP guides.
* [Access Profiles](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md) - What users get from their profiles, and who pays.
* [Teams, Business Units & Customers](by-subject/bifrost/enterprise/bifrost-enterprise-teams-business-units-customers.md) - The groups your IdP fills.
* [Role-Based Access Control](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md) - The permissions behind each role.
* [Audit Logs](by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md) - Sign-in history and every role and membership change.
