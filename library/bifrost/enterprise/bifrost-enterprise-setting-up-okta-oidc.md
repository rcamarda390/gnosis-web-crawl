---
title: "SSO using OIDC"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-okta/oidc.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use SSO using OIDC."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-oidc-2.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-okta/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSO using OIDC.

> Configure Okta as your identity provider for Bifrost Enterprise using OpenID Connect.

## Prerequisites

* An Okta account with admin access to create applications
* Bifrost Enterprise deployed and accessible
* Your Bifrost callback URL: https://<your-bifrost-domain>/login (under a server.base_path prefix: https://<your-bifrost-domain>/<prefix>/login; the SSO wizard shows the exact value)

## Step 1: Create an OIDC App

1. Open the Okta admin console

Sign in to https://<your-tenant>-admin.okta.com.

In the left navigation, go to Applications → Applications and click Create App Integration.

Okta admin console left nav with Applications → Applications highlighted

Open Applications from the left nav of the Okta admin console.

2. Select the app type

In the dialog that appears, set:

* Sign-in method: OIDC – OpenID Connect
* Application type: Web Application

Click Next.

Create App Integration dialog with OIDC – OpenID Connect and Web Application selected

Select OIDC – Web Application.

3. Fill in the app settings

Give the app a name - e.g. Bifrost Enterprise.

Under Grant type, enable Authorization Code only.

In Sign-in redirect URIs, add:

```
https://<your-bifrost-domain>/login
```

Under a server.base_path prefix, insert it before the path: https://<your-bifrost-domain>/<prefix>/login.

Optionally, to use claim discovery during setup, also add:

```
https://<your-bifrost-domain>/workspace/scim/oauth-discover-callback
```

Under a server.base_path prefix, insert it before the path: https://<your-bifrost-domain>/<prefix>/workspace/scim/oauth-discover-callback.

New Web App Integration form showing app name, grant type, redirect URIs, and assignment settings

New Web App Integration settings.

Under Assignments, select Skip group assignment for now.

Click Save.

## Step 2: Configure Claim Attributes

1. Open the Sign On tab

In your Bifrost Enterprise app, go to the Sign On tab.

Sign On tab in the Okta app settings

Sign On tab in the Okta app settings.

Scroll down to find the token claims section. This is where you control what attributes Okta includes in the JWT token sent to Bifrost.

Token claims table showing claim names, value expressions, and group filter configuration

Token claims - each row is a claim Okta will include in the JWT. \<br/> The Value column uses an Okta expression to pull from the user profile in the above example (e.g. user.division)

Any attribute you add here is available in Bifrost for role, team, or business unit mappings.

You can use an [Okta expression](https://help.okta.com/oie/en-us/content/topics/apps/federated-claims-overview.html) to derive or transform values:

```
user.department
user.profileUrl != null ? user.profileUrl : "default"
```

2. Add a groups claim

To sync group membership, add a groups claim under the OpenID Connect ID Token section. Set:

* Claim name: groups
* Value type: Groups
* Filter: Matches regex .* (or a tighter prefix like bifrost-.*)

Click Save.

> [!NOTE]
>
> This path works for the Org Authorization Server and adds the claim to ID tokens only. If you are using a Custom Authorization Server, expand the section below instead.

## Step 2: Configure Claim Attributes (cont. 1)

> [accordion] Using a Custom Authorization Server
>
> Use this path when Bifrost is configured with a Custom Authorization Server. This adds the groups claim through your authorization server and supports both ID and access tokens.
>
> 1. Navigate to Security → API → Authorization Servers
> 2. Select your authorization server (e.g. default)
>
> Authorization Servers list under Security → API in the Okta admin console
>
> Authorization Servers list in the Okta Security API settings.
>
> 3. Go to the Claims tab and click Add Claim
> 4. Configure the claim:
>
> | Field | Value |
> | - | - |
> | Name | groups |
> | Include in token type | ID Token, Always |
> | Value type | Groups |
> | Filter | Matches regex .* (or a prefix like bifrost-.*) |
> | Include in | Any scope |
>
> Add Claim dialog configured for the groups claim on a Custom Authorization Server
>
> Add Claim dialog configured for the groups claim on a Custom Authorization Server.
>
> 5. Click Create
