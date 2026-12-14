---
title: "SSO using OIDC: Step 6: Configure Bifrost (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-zitadel/oidc.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use SSO using OIDC: Step 6: Configure Bifrost (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-zitadel-oidc.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-zitadel-oidc-2.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-zitadel/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use SSO using OIDC: Step 6: Configure Bifrost (cont. 1).

## Step 6: Configure Bifrost (cont. 1)

If no rule matches, no role is assigned and login is denied.

Attribute-to-Team Mappings

Map a claim value to a Bifrost team. All matching rules apply.

* Use a specific value (e.g. engineering) to map that exact claim value to a named Bifrost team
* Use * as the value to sync the claim value directly as the team name
* Use ${*} to extract part of the string - e.g. Bifrost Playground: ${*} Team matches Bifrost Playground: Alpha Team and creates team Alpha

Attribute-to-Business Unit Mappings

Same wildcard support as team mappings.

* Use a specific value (e.g. platform) to map that exact claim value to a named Bifrost business unit
* Use ${*} to extract a substring as the business unit name - e.g. Bifrost Playground: ${*} BU matches Bifrost Playground: Alpha BU and creates business unit Alpha
* When a rule matches, the resolved business unit is assigned to the user. All matching rules apply, so a user can belong to several business units at once
* A business unit you assign by hand stays until you remove it, unless a mapping later grants the same one, in which case it follows your IdP. One granted from a claim is removed at a later sign-in where the attribute is present and no longer matches; a refreshed token that leaves the attribute out entirely doesn't remove it

Bifrost Attribute Mapping screen showing role mappings for urn:zitadel:iam:org:project:roles and team mapping with wildcard for groups

Attribute Mapping - map urn:zitadel:iam:org:project:roles values to Bifrost roles, and map groups to teams and business units.

Click Next when done.

5. Review and enable

Review your full configuration on the final screen - connection details and attribute mappings - then click Save & Enable.

Bifrost Review and Enable screen showing Zitadel domain, Client ID, role and team attribute mappings summary

Review & Enable - confirm your Zitadel domain, Client ID, and attribute mappings before activating the provider.

## Step 6: Configure Bifrost (cont. 2)

> [!WARNING]
>
> Restart your Bifrost server after enabling for the changes to take effect.

## How background sync works

Bifrost uses the service account credentials from this setup to sync users in the background every Directory sync interval (default 24 hours). During that sync, Bifrost reconciles imported users, role mappings, team mappings, and business-unit mappings from Zitadel. Background sync is turned off while SCIM Provisioning is on, because your IdP pushes changes instead.

Bifrost also refreshes each OIDC session when it expires (sessions last at least the configured [minimum session lifetime](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md), 30 minutes by default). If a session cannot be refreshed, Bifrost checks with Zitadel whether the user is still active; if Zitadel reports the user as inactive, Bifrost decommissions that user locally.

## Troubleshooting

Role claims missing in the token - enable Return user roles during authentication on the project (Step 2) and ensure the user has an active role authorization for the project.

invalid audience when validating the JWT - check the audience field in Bifrost. It must match the aud claim issued by Zitadel. Leaving it empty uses the project resource owner as the audience.

Service account cannot list users - confirm the service account has Org User Manager or Org Owner Viewer role in the organization. Regenerate the client secret if you've lost it - the original cannot be retrieved.

Redirect URI mismatch - Zitadel requires an exact string match. Check for trailing slashes and http vs https.
