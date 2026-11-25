---
title: "SSO using OIDC"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-zitadel/oidc.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use SSO using OIDC."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-zitadel-oidc-2.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-zitadel/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSO using OIDC.

> Configure Zitadel (cloud or self-hosted) as your identity provider for Bifrost Enterprise using OpenID Connect.

## Prerequisites

* A Zitadel instance (cloud at *.zitadel.cloud or self-hosted) with admin access
* An existing Zitadel Project in the organization you want to connect
* Bifrost Enterprise deployed and accessible
* Your Bifrost callback URL: https://<your-bifrost-domain>/login (under a server.base_path prefix: https://<your-bifrost-domain>/<prefix>/login; the SSO wizard shows the exact value)
* Bifrost [roles](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md) created for the roles you plan to map

## Step 1: Create a web application

1. Add a new application to your project

Open the Zitadel Console and go to Projects → your project → New Application.

Give it a name - e.g. Bifrost OIDC - and select Web as the application type.

Zitadel Create Application wizard showing Bifrost OIDC name and Web type selected

Create application - name it and select Web as the type.

2. Configure redirect URIs

On the Redirect URIs step, add your login callback to Redirect URIs:

```
https://<your-bifrost-domain>/login
```

Under a server.base_path prefix, insert it before the path: https://<your-bifrost-domain>/<prefix>/login.

Optionally, to use the Discover Claims feature during Bifrost setup, also add:

```
https://<your-bifrost-domain>/workspace/scim/oauth-discover-callback
```

Under a server.base_path prefix, insert it before the path: https://<your-bifrost-domain>/<prefix>/workspace/scim/oauth-discover-callback.

Discover Claims opens a one-time sign-in popup during configuration so Bifrost can inspect the exact JWT your Zitadel tenant sends - useful for verifying role claims are present before you build your attribute mappings. You can skip it and add the URL later if needed.

Zitadel application redirect URIs step showing the Bifrost login and discovery callback URLs

Redirect URIs - the login callback is required; the discovery callback is optional and only used during initial setup.

3. Copy the Client ID

After saving, open the application detail page. Copy the Client ID shown in the OIDC Settings section.

Zitadel Bifrost OIDC application detail page showing Client ID in the OIDC Settings section

Application OIDC settings - copy the Client ID. You will need it when configuring Bifrost.

## Step 2: Enable role claims on the project (optional)

> [!NOTE]
>
> Skip this step if you plan to map roles using a different claim (e.g. groups or a custom attribute) rather than Zitadel project roles.

1. Enable Return user roles during authentication

Open Projects → your project → General and enable:

* Return user roles during authentication - required for role claims to appear in the token
* Only authorized users can authenticate - enforces that every user has at least one project role

Zitadel project General settings showing Return user roles during authentication checkbox enabled

Project General settings - enable Return user roles during authentication to include role claims in the token.

Note the Project ID - you will need it for the Bifrost configuration.

> [!NOTE]
>
> Without Return user roles during authentication, the token will not contain role claims, and sign-in is refused for every user: Bifrost has no default role.

## Step 3: Create project roles (optional)

1. Add roles to the project

In the same project, open the Roles tab and create a role for each Bifrost role you plan to map (e.g. Bifrost-Admin, Bifrost-Viewer).

Zitadel project Roles tab showing Bifrost-Admin and Bifrost-Viewer roles created

Project Roles - create roles that match the values you will use in Bifrost attribute mappings.

2. Assign roles to users

Go to Role Assignments and authorize each user to the relevant project roles.

Zitadel Role Assignments screen showing users assigned to Bifrost-Admin and Bifrost-Viewer roles

Role Assignments - each user needs at least one project role authorization for the role claim to appear in their token.
