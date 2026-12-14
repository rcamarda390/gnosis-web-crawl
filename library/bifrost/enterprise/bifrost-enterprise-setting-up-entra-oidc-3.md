---
title: "SSO using OIDC: Step 9: Configure Bifrost"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use SSO using OIDC: Step 9: Configure Bifrost."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-oidc.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-oidc-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-oidc-4.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use SSO using OIDC: Step 9: Configure Bifrost.

## Step 9: Configure Bifrost

1. Open User Provisioning and choose Entra

In your Bifrost dashboard, go to Governance → User Provisioning.

Select Microsoft Entra as the identity provider and click Next.

Bifrost Choose Provider screen with Microsoft Entra highlighted

Select Microsoft Entra from the list of identity providers.

2. Fill in the provider configuration

Enter the credentials you collected in Steps 2 and 4:

| Field | Value |
| - | - |
| Client ID | Application (client) ID from Step 2 |
| Tenant ID | Directory (tenant) ID from Step 2 |
| Client Secret | The secret value from Step 4 |
| Audience | Your Client ID (optional, defaults to Client ID) |
| App ID URI | api://{client-id} (optional, for v1.0 tokens) |

Click Verify & Next to confirm the connection.

3. Discover claims

On the Attribute Mapping screen, click Discover Claims.

Bifrost opens a sign-in popup - no session is created. Once you authenticate, it returns the exact claims your Entra tenant is sending in the JWT.

Use this to confirm that the attributes you configured in Steps 3 and 6 - such as roles and groups - are present before building your mappings.

Bifrost Discover Claims screen listing all claims returned by Entra including roles, groups, email, and custom attributes

Discover Claims - shows the exact claims Entra is returning in the JWT, including roles, groups, and any custom attributes.

4. Set up attribute mappings

Use the sections below the claim list to map Entra claim values to Bifrost roles, teams, and business units.

Attribute-to-Role Mappings

Map a claim value to a Bifrost role. All matching rules are evaluated. If several rules match, Bifrost picks one using your chosen resolution strategy:

* The role with the most permissions (default)
* The first matching role, by list order (drag rows to set priority)

If no rule matches, no role is assigned and login is denied.

Attribute-to-Team Mappings

Map a claim value to a Bifrost team. All matching rules apply.

## Step 9: Configure Bifrost (cont. 1)

* Use a specific value (e.g. engineering) to map that exact claim value to a named Bifrost team
* Use * as the value to sync the claim value directly as the team name
* Use ${*} to extract part of the string - e.g. Bifrost Playground: ${*} Team matches Bifrost Playground: Alpha Team and creates team Alpha

Attribute-to-Business Unit Mappings

Same wildcard support as team mappings.

* Use a specific value (e.g. platform) to map that exact claim value to a named Bifrost business unit
* Use ${*} to extract a substring as the business unit name
* When a rule matches, the resolved business unit is assigned to the user. All matching rules apply, so a user can belong to several business units at once

Bifrost Attribute Mapping screen showing role, team, and business unit mapping rules

Attribute Mapping - configure role, team, and business unit rules based on the claims Entra sends.

> [!NOTE]
>
> Setting a value to * maps the claim value directly as the entity name. Value comparisons are case-insensitive.

Click Next when done.

5. Review and enable

Review your configuration on the final screen, then click Enable.

> [!WARNING]
>
> Restart your Bifrost server after enabling for the changes to take effect.

## How background sync works

If you granted the API permissions in Step 5, Bifrost uses them to sync users in the background every Directory sync interval (default 24 hours). During that sync, Bifrost reconciles imported users, role mappings, team mappings, and business-unit mappings from Entra. Background sync is turned off while SCIM Provisioning is on, because your IdP pushes changes instead.

Bifrost also refreshes each OIDC session when it expires (sessions last at least the configured [minimum session lifetime](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md), 30 minutes by default). If a session cannot be refreshed, Bifrost checks with Entra whether the user is still active; if Entra reports the user as inactive, Bifrost decommissions that user locally.
