---
title: "SSO using OIDC"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use SSO using OIDC."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-oidc-2.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSO using OIDC.

> Configure Microsoft Entra ID (Azure AD) as your identity provider for Bifrost Enterprise using OpenID Connect.

## Prerequisites

* A Microsoft Azure account with admin access to create app registrations in Entra ID
* Bifrost Enterprise deployed and accessible
* Your Bifrost callback URL: https://<your-bifrost-domain>/login (under a server.base_path prefix: https://<your-bifrost-domain>/<prefix>/login; the SSO wizard shows the exact value)

## Step 1: Register an application

1. Open App registrations

Sign in to the [Azure Portal](https://portal.azure.com) and navigate to Microsoft Entra ID → App registrations.

Click New registration.

2. Fill in the registration form

Configure the new registration:

| Field | Value |
| - | - |
| Name | Bifrost SSO |
| Supported account types | Accounts in this organizational directory only (Single tenant) |
| Redirect URI | Web: https://<your-bifrost-domain>/login (or https://<your-bifrost-domain>/<prefix>/login under a server.base_path) |

Register an Application dialog in Microsoft Entra showing name, account type, and redirect URI fields

New application registration form - enter the app name, account type, and redirect URI.

Click Register.

> [!TIP]
>
> You can add an app icon to make the application easily recognizable. The Bifrost logo is available at https://www.getmaxim.ai/bifrost/bifrost-logo-only.png.

3. Add the second redirect URI

After registering, go to Authentication and add a second redirect URI for the attribute discovery flow:

| URI | Purpose |
| - | - |
| https://<your-bifrost-domain>/login | OIDC sign-in callback; under a server.base_path: https://<your-bifrost-domain>/<prefix>/login |
| https://<your-bifrost-domain>/workspace/scim/oauth-discover-callback | Attribute discovery callback; under a server.base_path: https://<your-bifrost-domain>/<prefix>/workspace/scim/oauth-discover-callback |

Authentication blade showing the two Bifrost redirect URIs configured

Authentication blade - confirm both redirect URIs are listed.

## Step 2: Capture app registration information

1. Copy your Client ID and Tenant ID

Navigate to App registrations → Bifrost SSO → Overview.

Entra App Registration Overview page showing Application (client) ID and Directory (tenant) ID in the Essentials section

App Registration Overview - copy the Application (client) ID and Directory (tenant) ID from the Essentials section.

| Value | Where to find |
| - | - |
| Application (client) ID | Overview → Essentials |
| Directory (tenant) ID | Overview → Essentials |

## Step 3: Create app roles (optional)

1. Add roles to the app registration

> [!NOTE]
>
> This step is optional. App roles are one way to assign Bifrost roles to users, but you can also map any other Entra attribute (e.g. groups, department) instead. Role mapping itself is required.

In your app registration, go to App roles and click Create app role.

Create a role for each Bifrost role you want to use. For example, for the Viewer role:

| Field | Value |
| - | - |
| Display name | Viewer |
| Allowed member types | Users/Groups |
| Value | viewer |
| Description | Viewer role on Bifrost |
| State | Enabled |

Repeat with developer and admin.

Entra App Roles list showing Admin, Developer, and Viewer roles configured for the Bifrost Enterprise application

App Roles list - Admin, Developer, and Viewer roles configured for the application.

## Step 4: Create a client secret

1. Generate a secret

In your app registration, go to Certificates & secrets and click New client secret.

| Field | Value |
| - | - |
| Description | Bifrost Enterprise Secret |
| Expires | Choose based on your security policy (e.g. 24 months) |

Click Add.

Entra Certificates and secrets page showing the client secret value

Certificates & secrets - click New client secret and copy the value immediately after saving.

> [!WARNING]
>
> Copy the secret Value immediately - it is only shown once. Do not copy the Secret ID by mistake.
