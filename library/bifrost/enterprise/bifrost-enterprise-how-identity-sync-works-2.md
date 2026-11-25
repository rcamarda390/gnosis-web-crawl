---
title: "How Identity Sync Works: What happens at sign-in"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use How Identity Sync Works: What happens at sign-in."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works-3.md
---

# How Identity Sync Works

> Source: https://docs.getbifrost.ai/enterprise/how-identity-sync-works.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Identity Sync Works: What happens at sign-in.

## What happens at sign-in

Every time someone signs in, Bifrost:

1. Verifies the sign-in with your IdP.
2. Finds the user, or creates them if they're new (not in SCIM-only mode).
3. Combines the token with what it remembers. Bifrost keeps a memory of the last value your IdP sent for each attribute. If this token leaves an attribute out, the remembered value is used. If the token includes the attribute, even as an empty value, the new value replaces the old one. This stops a slimmed-down token from accidentally stripping someone's access, while still letting your IdP remove access deliberately.
4. Decides the user's role from your attribute mappings for roles. If no role can be decided, the sign-in is refused (see below).
5. Updates teams, business units, projects, and access profiles from your mapping rules.

In SCIM only mode the token's claims are ignored: steps 3 to 5 use what SCIM last sent for the user instead.

## When a sign-in is refused

There is no default role in Bifrost, not even for the very first user. Every sign-in must resolve to a role, or Bifrost refuses it. A refused sign-in never deletes an account, and a new user who is refused is not created.

Whether a returning user keeps their role depends on why the sign-in was refused:

| Situation | Signed in? | The user's current role |
| - | - | - |
| The token (or memory) has a role attribute that matches an attribute mapping for roles | Yes | Set from the matching mapping |
| You have no attribute mappings for roles, the IdP sends no role claim, and the user already has a role | Yes | Kept |
| Neither the token nor memory has any attribute your attribute mappings for roles look at | Refused | Kept. The token is not applied, so nothing about the user changes. |
| The token has a role attribute, but its value matches no attribute mapping for roles | Refused | Removed |
| An attribute mapping for roles matches, but names a role that doesn't exist in Bifrost | Refused | Removed |
| SCIM-only mode, and what SCIM last sent for the user resolves no role | Refused | Kept, but not used. The user can't sign in until SCIM sends data that resolves a role. |

When a role is removed:

* The access profiles that role gave the user are removed with it.
* Their teams, business units, projects, and other access profiles are still updated from the token, as on a successful sign-in.
* Their account is kept. Once your IdP sends a value that matches an attribute mapping for roles, their next sign-in gives them a role again.

Admins with User Provisioning: Update permission get a Sign-in refused notification explaining why, at most once an hour per user and reason.

To set up your first admin, map an IdP group or attribute to the Admin role before anyone signs in.

## From your attribute mappings for roles

Each attribute mapping for roles says "when attribute X has value Y, give role Z". When a user matches more than one mapping, your role resolution setting decides:

* The role with the most permissions, ties by list order (default) - someone matching both Viewer and Admin becomes Admin.
* The first matching role, by list order - the order of your mappings decides.

A mapping with the value * matches any value of that attribute. It is an ordinary mapping, not a fallback: it only matches when the attribute is present.

If you have no attribute mappings for roles, Bifrost reads the role claim your IdP sends and matches it to a Bifrost role of the same name (ignoring case).
