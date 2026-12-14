---
title: "SSO using OIDC: Step 5: Configure Bifrost (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-google-workspace/oidc.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use SSO using OIDC: Step 5: Configure Bifrost (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-google-workspace-oidc.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-google-workspace-oidc-2.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-google-workspace/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use SSO using OIDC: Step 5: Configure Bifrost (cont. 1).

## Step 5: Configure Bifrost (cont. 1)

* Use a specific value (e.g. engineering) to map that exact claim value to a named Bifrost team
* Use * as the value to sync the claim value directly as the team name
* Use ${*} to extract part of the string - e.g. Bifrost Playground: ${*} Team matches Bifrost Playground: Alpha Team and creates team Alpha

Attribute-to-Business Unit Mappings

Same wildcard support as team mappings.

* Use a specific value (e.g. platform) to map that exact claim value to a named Bifrost business unit
* Use ${*} to extract a substring as the business unit name - e.g. Bifrost Playground: ${*} BU matches Bifrost Playground: Alpha BU and creates business unit Alpha
* When a rule matches, the resolved business unit is assigned to the user. All matching rules apply, so a user can belong to several business units at once
* A business unit you assign by hand stays until you remove it, unless a mapping later grants the same one, in which case it follows your IdP. One granted from a claim is removed at a later sign-in where the attribute is present and no longer matches; a refreshed token that leaves the attribute out entirely doesn't remove it

Bifrost Attribute Mapping screen showing role, team, and business unit mapping rules

Attribute Mapping - configure role, team, and business unit rules based on the claims Google sends.

Bifrost custom attribute mapping configuration

Custom attribute mapping - map any custom claim from Google to a Bifrost role, team, or business unit.

Click Next when done.

5. Review and enable

Review your configuration on the final screen, then click Enable.

> [!WARNING]
>
> Restart your Bifrost server after enabling for the changes to take effect.

## How background sync works

Bifrost uses the Directory API credentials from this setup to sync users in the background every Directory sync interval (default 24 hours). During that sync, Bifrost reconciles imported users, role mappings, team mappings, and business-unit mappings from Google Workspace. Background sync is turned off while SCIM Provisioning is on, because your IdP pushes changes instead.

Bifrost also refreshes each OIDC session when it expires (sessions last at least the configured [minimum session lifetime](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md), 30 minutes by default). If a session cannot be refreshed, Bifrost checks with Google whether the user is still active; if Google reports the user as inactive, Bifrost decommissions that user locally.

## Optional next steps

Real-time user sync - OIDC provisions users on first login and the Directory API runs a background sync every Directory sync interval (default 24 hours). For closer to real-time provisioning via SCIM, see [SCIM with Google Workspace](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-google-workspace-scim.md).

## Troubleshooting

admin_policy_enforced or access_denied during OAuth - the Workspace admin has blocked third-party OAuth apps. In the Admin Console, go to Security → Access and data control → API controls and allow the Bifrost OAuth client.

unauthorized_client: Client is unauthorized to retrieve access tokens - the service account Unique ID and scopes in Domain-Wide Delegation don't match. Re-enter the numeric Unique ID from the service account Details tab (not the client email or OAuth client ID).

Not Authorized to access this resource/api from Directory API - the impersonated adminEmail is missing the User Management Admin role. Promote them in Admin Console → Admin roles. Also confirm the Admin SDK API is enabled in the Cloud project.

domain_mismatch - use the primary domain, not an alias.

Users see a consent prompt every login - on the OAuth consent screen, ensure the app is Published (or Internal for Workspace-only) so it doesn't stay in testing mode.
