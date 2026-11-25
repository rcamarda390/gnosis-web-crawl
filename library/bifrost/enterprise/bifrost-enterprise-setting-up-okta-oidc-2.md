---
title: "SSO using OIDC: Step 3: Assign Users in Okta"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-okta/oidc.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use SSO using OIDC: Step 3: Assign Users in Okta."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-oidc.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-oidc-3.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-okta/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSO using OIDC: Step 3: Assign Users in Okta.

## Step 3: Assign Users in Okta

1. Open the Assignments tab

In your Bifrost Enterprise app, go to the Assignments tab.

Click Assign → Assign to People or Assign to Groups.

Assignments tab in the Bifrost Enterprise Okta app with Assign button highlighted

Assigning users or groups to the Bifrost Enterprise application.

2. Select users or groups

Select the users or groups that should have access to Bifrost and click Done.

Selecting users or groups to assign to the Bifrost Enterprise application

Selecting users or groups to assign to the Bifrost Enterprise application.

> [!NOTE]
>
> Only users explicitly assigned to the application can authenticate via Okta.

## Step 4: Copy Your Credentials

1. Copy the Client ID and Secret

Open the General tab of your Bifrost Enterprise app.

Copy the following - you will need them in Step 5:

* Client ID
* Client Secret (click to reveal)

General tab of the Okta app showing Client ID and Client Secret fields

Client ID and Client Secret on the General tab.

2. Note your Issuer URL

Your issuer URL depends on which authorization server you use:

| Authorization Server | Issuer URL |
| - | - |
| Org (default) | https://<your-tenant>.okta.com |
| Custom | https://<your-tenant>.okta.com/oauth2/<server-id> |

3. Create an API token (optional)

If you want Bifrost to automatically sync users and groups from Okta every Directory sync interval (default 24 hours), you need to create an API token.

Go to Security → API → Tokens and click Create token. Give it a name, then copy the token value - it will only be shown once.

Security → API → Tokens page in Okta with Create Token button

Create an API token under Security → API → Tokens.

> [!NOTE]
>
> This background sync runs every Directory sync interval (default 24 hours) and reconciles users, roles, and group memberships. It is turned off while SCIM Provisioning is enabled, so you can skip this if you plan to rely on SCIM push.

## Step 5: Configure Bifrost

1. Open User Provisioning and choose Okta

In your Bifrost dashboard, go to Governance → User Provisioning.

Select Okta as the identity provider and click Next.

Bifrost Choose Provider screen with Okta selected

Select Okta from the list of identity providers.

2. Fill in the provider configuration

Enter the credentials you copied in Step 4:

* Issuer URL: your Okta issuer URL
* Authorization Server: Org or Custom - match your Okta setup
* Client ID: from the Okta app General tab
* Client Secret: from the Okta app General tab
* Audience: required only for Custom Authorization Server
* API Token: optional - paste the token from Step 4 if you want background sync every Directory sync interval (default 24 hours)
* Sync all users: with an API token, choose which Okta users that sync keeps. On (the default) keeps every user assigned to the app except suspended and deactivated ones; off keeps active users only. In config.json or Helm this is syncAllUsers under the SCIM provider config.

Click Verify & Next to confirm the connection.

Bifrost Provider Configuration form with Issuer URL, Authorization Server, Client ID, Client Secret, and API Token fields

Provider Configuration - enter your Okta credentials and verify the connection.

3. Discover claims

On the Attribute Mapping screen, click Discover Claims.

Bifrost opens a sign-in popup - no session is created.

Once you authenticate, it returns the exact claims your Okta tenant is sending in the JWT.

Use this to confirm that the attributes you set up in Step 2 - such as groups, department, or division - are present before building your mappings.

Bifrost Discover Claims screen listing all claims returned by Okta including groups, email, and custom attributes

Discover Claims shows the exact claims Okta is returning for your user, including groups and any custom profile attributes.

4. Set up attribute mappings
