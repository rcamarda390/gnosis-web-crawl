---
title: "SSO using OIDC: Step 5: Configure Bifrost"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-keycloak/oidc.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use SSO using OIDC: Step 5: Configure Bifrost."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-keycloak-oidc.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-keycloak-oidc-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-keycloak-oidc-4.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-keycloak/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSO using OIDC: Step 5: Configure Bifrost.

## Step 5: Configure Bifrost

1. Open User Provisioning and choose Keycloak

In your Bifrost dashboard, go to Governance → User Provisioning.

Select Keycloak as the identity provider and click Next.

Bifrost Choose Provider screen with Keycloak card selected

Select Keycloak from the list of identity providers.

2. Fill in the provider configuration

Enter the details from the previous steps:

* Server URL: your Keycloak base URL - no /realms/... suffix (e.g. https://keycloak.company.com)
* Realm: your realm name (e.g. Bifrost)
* Client ID: the client ID you set in Step 1 (e.g. bifrost-oidc)
* Client Secret: copied from Step 2
* Audience: optional - leave blank to default to the Client ID
* Team IDs Field (Optional): leave as groups to match the mapper you created in Step 3

Click Verify & Next to confirm the connection.

Bifrost Provider Configuration form for Keycloak with Server URL, Realm, Client ID, Client Secret, and Team IDs Field filled in

Provider Configuration - enter your Keycloak Server URL, Realm, Client ID, and Client Secret.

3. Discover claims

On the Attribute Mapping screen, click Discover Claims.

Bifrost opens a sign-in popup with your Keycloak realm - no session is created.

Once you authenticate, it returns the exact claims your Keycloak tenant is sending in the JWT. Confirm that groups and realm_access.roles appear before building your mappings.

Bifrost Discover Claims screen showing claims including email, groups with /Engineering and /Platform paths, and realm\_access with roles array

Discover Claims shows the live JWT from Keycloak - confirm groups (full paths) and realm\_access.roles are present.

4. Set up attribute mappings

Use the sections below the claim list to map Keycloak claim values to Bifrost roles, teams, and business units.

Attribute-to-Role Mappings

Map a claim value to a Bifrost role. All matching rules are evaluated. If several rules match, Bifrost picks one using your chosen resolution strategy:

## Step 5: Configure Bifrost (cont. 1)

* The role with the most permissions (default)
* The first matching role, by list order (drag rows to set priority)

If no rule matches, no role is assigned and login is denied.

Example: map realm_access.roles → realm-admin → Admin, and realm_access.roles → bifrost-viewer → Viewer.

Attribute-to-Team Mappings

Map a claim value to a Bifrost team. All matching rules apply. Three value formats work:

* Exact value - e.g. /Engineering maps that specific group to a fixed team name
* * - syncs the claim value directly as the team name
* /${*} - extracts the group name from Keycloak's full group path - e.g. /${*} matches /Engineering and creates team Engineering, and matches /Platform and creates team Platform

Attribute-to-Business Unit Mappings

Same wildcard support as team mappings. Three value formats work:

* Exact value - maps a specific claim value to a fixed business unit name
* * - syncs the claim value directly as the business unit name
* /${*} - extracts the group name from Keycloak's full group path, same as team mappings (e.g. /${*} on /Engineering → business unit Engineering)
* When a rule matches, the resolved business unit is assigned to the user. All matching rules apply, so a user can belong to several business units at once
* A business unit you assign by hand stays until you remove it, unless a mapping later grants the same one, in which case it follows your IdP. One granted from a claim is removed at a later sign-in where the attribute is present and no longer matches; a refreshed token that leaves the attribute out entirely doesn't remove it

Bifrost Attribute Mapping screen showing realm\_access.roles mapped to Admin and Viewer roles, and groups mapped with /\$\{\*} wildcard to extract team names

Attribute Mapping - role rules use realm\_access.roles, team rules use groups with /\$\{\*} to extract the team name from Keycloak's full group path.

Click Next when done.

5. Review and enable

## Step 5: Configure Bifrost (cont. 2)

Review your configuration on the final screen and click Enable.

> [!WARNING]
>
> Restart your Bifrost server after enabling for the changes to take effect.
