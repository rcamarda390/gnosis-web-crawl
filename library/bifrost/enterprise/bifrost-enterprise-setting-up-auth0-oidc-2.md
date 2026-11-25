---
title: "SSO using OIDC: Step 3: Create a Machine-to-Machine app for bulk sync (optional)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-auth0/oidc.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use SSO using OIDC: Step 3: Create a Machine-to-Machine app for bulk sync (optional)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-auth0-oidc.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-auth0-oidc-3.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-auth0/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSO using OIDC: Step 3: Create a Machine-to-Machine app for bulk sync (optional).

## Step 3: Create a Machine-to-Machine app for bulk sync (optional)

> [!NOTE]
>
> This step is only required if you want Bifrost to import users in bulk and sync them in the background every 24 hours. If you only need SSO login, skip this step.

1. Create a Machine-to-Machine application

Go to Applications → Applications and click Create Application.

Give it a name - e.g. Bifrost Bulk Sync - and select Machine to Machine Application.

Click Create.

2. Authorize the Management API

On the next screen, select the Auth0 Management API and grant the following scopes:

* read:users
* read:user_idp_tokens
* read:roles
* read:role_members

Click Authorize.

3. Copy the M2M credentials

Open the Settings tab of your Bifrost Bulk Sync app and copy:

* Client ID
* Client Secret

Auth0 Bifrost Bulk Sync Machine to Machine application Settings tab showing Client ID and Client Secret

Machine-to-Machine app credentials - these are used in Bifrost to authorize background user sync via the Auth0 Management API.

## Step 4: Configure Bifrost

1. Open User Provisioning and choose Auth0

In your Bifrost dashboard, go to Governance → User Provisioning.

Select Auth0 as the identity provider and click Next.

Bifrost Choose Provider screen with Auth0 highlighted

Choose Provider - select Auth0 from the list of supported identity providers.

2. Fill in the provider configuration

Enter the credentials you collected in Steps 1 and 3:

| Field | Value |
| - | - |
| Domain | Your Auth0 domain, e.g. your-tenant.us.auth0.com |
| Client ID | From the Bifrost OIDC app Settings tab |
| Client Secret | From the Bifrost OIDC app Settings tab |
| M2M Client ID | From the Bifrost Bulk Sync app (optional) |
| M2M Client Secret | From the Bifrost Bulk Sync app (optional) |

Click Verify & Next to confirm the connection.

3. Discover claims

On the Attribute Mapping screen, click Discover Claims.

Bifrost opens a sign-in popup - no session is created. Once you authenticate, it returns the exact claims your Auth0 tenant is sending in the JWT.

Confirm that the roles claim is present and contains the expected values before building your mappings.

Bifrost Discover Claims screen showing all claims returned by Auth0 including email, roles, and standard OIDC fields

Discover Claims - authenticate once to see the exact JWT claims Auth0 sends, including the roles claim added by your Post Login Action.

4. Set up attribute mappings

Use the sections below the claim list to map Auth0 claim values to Bifrost roles, teams, and business units.

Attribute-to-Role Mappings

Map a claim value to a Bifrost role. All matching rules are evaluated. If several rules match, Bifrost picks one using your chosen resolution strategy:

* The role with the most permissions (default)
* The first matching role, by list order (drag rows to set priority)

If no rule matches, no role is assigned and login is denied.

Attribute-to-Team Mappings

Map a claim value to a Bifrost team. All matching rules apply.
