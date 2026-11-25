---
title: "How Identity Sync Works: When someone leaves"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use How Identity Sync Works: When someone leaves."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works-3.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works-5.md
---

# How Identity Sync Works

> Source: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Identity Sync Works: When someone leaves.

## When someone leaves

### What removes a user

| Event | SCIM Provisioning off | Both | SCIM only |
| - | - | - | - |
| SCIM deactivates the user (active: false) | - | Removed | Removed |
| SCIM deletes the user | - | Removed | Removed |
| A session refresh fails and your IdP reports the user inactive | Removed | Removed | Not removed |
| Background sync finds the user disabled, unassigned, or gone | Removed | - | - |
| An admin deletes the user in the dashboard or API | Removed | Removed | Removed |
| A sign-in is refused | Not removed | Not removed | Not removed |

A failed session refresh on its own never removes anyone. The user is signed out and asked to sign in again. Bifrost removes the user only when, after the refresh fails, it checks with your IdP's directory and your IdP reports the user as inactive or gone. If your IdP has no directory API, or the check fails, the user is kept.

### What removal does

When a user is removed, Bifrost:

* Removes their virtual keys and all their access profiles.
* Removes their team, business unit, and MCP memberships.
* Ends their dashboard and desktop-agent sessions.
* Removes their personal budget and rate limit.

Service accounts are never removed this way.

## Background sync and sessions

| Mechanism | How often | Notes |
| - | - | - |
| Sign-in | Every sign-in | Full update. |
| Session refresh | When a session expires | Bifrost silently refreshes the session with your IdP and re-applies the token. |
| Session sweep | Every 24 hours | Refreshes sessions about to expire and removes users your IdP reports as gone. Skipped when SCIM Provisioning is on. |
| Directory sync | Every Directory sync interval (default 24 hours, from 1 hour to 30 days) | Re-reads users from your IdP's directory: creates, updates, and removes users. Needs directory API credentials. Skipped when SCIM Provisioning is on. |
| SCIM push | Real time | Whenever your IdP sends a change. |

> [!WARNING]
>
> When SCIM Provisioning is on, the background jobs are off and the dashboard's Sync users and bulk import are unavailable. Your IdP must push every
> change, including removals. Check that your IdP's SCIM connector has deprovisioning turned on.

A refresh token can carry fewer claims than the original sign-in token. Because Bifrost remembers each attribute and only treats an attribute as changed when it is actually present, a slim refresh token never strips anyone's access.

### Which token Bifrost reads

* Most providers (Google, Okta, Entra, Auth0, generic OIDC): the ID token.
* Keycloak: the access token, because Keycloak puts its roles there.

## Applying rule changes to existing users

Mapping rules apply to each user at their next sign-in or SCIM push. To apply them to everyone now, save your rules and choose one of:

* Reconcile existing users - Re-evaluates every user against the new rules, using the data Bifrost stored at their last sign-in or SCIM push. In SCIM-only mode it uses what SCIM sent.
* Sync users from your IdP - Re-reads users from your IdP's directory (SCIM Provisioning off only). Best when stored data may be out of date.
* Not now - Users pick up the rules at their next sign-in or SCIM push.

Before running a reconcile:

* Preview changes for existing users shows a sample of users who would gain or lose a role, team, business unit, access profile, or project, including anyone who would lose every access profile and with it their keys.
* Check a specific user shows exactly what would change for one person.
* Keep users with missing data unchanged - When on, a user whose stored data lacks an attribute is left alone. When off (default), a missing attribute counts as empty, so whatever it granted is removed.

Reconcile skips service accounts, users an admin created by hand, and users with no stored data. A preview is tied to the rules it was made with, so if the rules change before you apply it, Bifrost asks you to preview again.
