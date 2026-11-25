---
title: "SSO using OIDC"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-google-workspace/oidc.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use SSO using OIDC."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-google-workspace-oidc-2.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-google-workspace/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSO using OIDC.

> Configure Google Workspace as your identity provider for Bifrost Enterprise using OAuth 2.0 / OIDC.

## Prerequisites

* A Google Workspace domain with Super Admin access to the Admin console
* A Google Cloud project where you can create OAuth clients and service accounts
* Bifrost Enterprise deployed and accessible
* Your Bifrost callback URL: https://<your-bifrost-domain>/login (under a server.base_path prefix: https://<your-bifrost-domain>/<prefix>/login; the SSO wizard shows the exact value)
* Bifrost [roles](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md) created for the roles you plan to map

## Step 1: Configure the OAuth consent screen

1. Open the OAuth consent screen

In the Google Cloud Console, go to APIs & Services → OAuth consent screen.

Google Cloud Console APIs and Services section with OAuth consent screen option highlighted

OAuth consent screen - choose Internal for Workspace-only access or External for all Google accounts.

Choose Internal if you only want Workspace users, or External otherwise.

Fill in the App name, support email, and developer contact information.

2. Add the required scopes

Add the following scopes:

* openid
* profile
* email

Click Save and Continue.

## Step 2: Create an OAuth client ID

1. Create a new credential

Go to APIs & Services → Credentials and click Create credentials → OAuth client ID.

Google Cloud Console Create credentials dropdown with OAuth client ID option

Create credentials - select OAuth client ID to generate a client for Bifrost.

2. Configure the OAuth client

Set the following values:

| Field | Value |
| - | - |
| Application type | Web application |
| Name | Bifrost Enterprise |
| Authorized JavaScript origins | https://<your-bifrost-domain> |
| Authorized redirect URIs | https://<your-bifrost-domain>/login (or https://<your-bifrost-domain>/<prefix>/login under a server.base_path) |

Click Create.

3. Copy your credentials

Copy the Client ID and Client Secret - you will need them in Step 5.

## Step 3: Create a service account for Directory API access (optional)

> [!NOTE]
>
> Skip this section if you only need SSO login and do not want directory-based user import or team sync.

1. Create the service account

Go to IAM & Admin → Service Accounts and click Create service account.

Google Cloud Console Service Accounts page with Create service account button

Create a service account - the account is used to call the Admin Directory API on behalf of Bifrost.

Give it a name (e.g. bifrost-provisioning). Skip the Grant this service account access to project step - no GCP IAM roles are required; access is granted via domain-wide delegation in Step 4.

2. Generate a JSON key

Open the service account, go to Keys → Add Key → Create new key, and select JSON.

Service account Keys tab with Add Key dropdown and Create new key option selected

Create a new JSON key - download and store the file securely. This is the only time you can download it.

Download and store the JSON key file securely.

3. Copy the Unique ID

From the service account Details tab, copy the Unique ID - a numeric value, not the email or the OAuth Client ID.
