---
title: "SSO using OIDC: Step 4: Configure token settings"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-zitadel/oidc.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use SSO using OIDC: Step 4: Configure token settings."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-zitadel-oidc.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-zitadel-oidc-3.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-zitadel/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSO using OIDC: Step 4: Configure token settings.

## Step 4: Configure token settings

1. Set auth token type and enable claims

In the application settings, go to Token Settings:

1. Set Auth Token Type to JWT
2. Enable Add user roles to the access token
3. Enable User Info inside ID Token

Zitadel application token settings showing JWT type selected and Add user roles to access token enabled

Token settings - set JWT token type and enable roles and profile info in the ID token.

## Step 5: Create a service account for bulk sync (optional)

> [!NOTE]
>
> This step is only required if you want Bifrost to import users in bulk and sync them in the background every 24 hours. If you only need SSO login, skip this step.

1. Create the service account

Navigate to Users → Service Accounts → New.

Name it (e.g. Bifrost Service Account) and create it.

2. Generate a client secret

Open the service account and go to Actions → Generate Client Secret.

Zitadel Bifrost Service Account page with Actions menu open showing Generate Client Secret option

Generate a client secret for the service account - copy both the Client ID and Client Secret immediately.

Copy the Client ID and Client Secret immediately - the secret is shown only once.

> [!WARNING]
>
> Store the service account Client Secret in your password manager. It cannot be retrieved after this screen.

3. Grant the service account org access

Go to Organization → Managers → Add Manager, select the service account, and assign it the Org User Manager role (or Org Owner Viewer for broader visibility).

Zitadel Add an Administrator dialog showing Bifrost Service Account being added with org manager role

Organization Managers - add the service account as an admin so Bifrost can list users for directory sync.

## Step 6: Configure Bifrost

1. Open User Provisioning and choose Zitadel

In your Bifrost dashboard, go to Governance → User Provisioning.

Select Zitadel as the identity provider and click Next.

Bifrost Choose Provider screen with Zitadel highlighted

Choose Provider - select Zitadel from the list of supported identity providers.

2. Fill in the provider configuration

Enter the credentials you collected in the steps above:

| Field | Value |
| - | - |
| Domain | Your Zitadel host, e.g. my-instance.zitadel.cloud or auth.company.com (no scheme, no path) |
| Project ID | Project ID from Step 2 |
| Client ID | Web Application Client ID from Step 1 |
| Audience | Optional access-token audience override |
| Service Account Client ID | From Step 5 (optional - bulk sync only) |
| Service Account Client Secret | From Step 5 (optional - bulk sync only) |

Click Verify & Next to confirm the connection.

Bifrost Provider Configuration form for Zitadel showing Domain, Project ID, Client ID, and Service Account fields with connection verified

Provider Configuration - enter your Zitadel domain, Project ID, Client ID, and service account credentials, then verify the connection.

3. Discover claims

On the Attribute Mapping screen, click Discover Claims.

Bifrost opens a sign-in popup - no session is created.

Once you authenticate, it returns the exact claims your Zitadel tenant is sending in the JWT - including project roles, groups, and any custom metadata. Use this to confirm the urn:zitadel:iam:org:project:roles claim is present before building your mappings.

4. Set up attribute mappings

Use the sections below the claim list to map Zitadel claim values to Bifrost roles, teams, and business units.

Attribute-to-Role Mappings

Map a claim value to a Bifrost role. All matching rules are evaluated. If several rules match, Bifrost picks one using your chosen resolution strategy:

* The role with the most permissions (default)
* The first matching role, by list order (drag rows to set priority)
