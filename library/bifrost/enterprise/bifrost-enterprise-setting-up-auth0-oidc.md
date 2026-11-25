---
title: "SSO using OIDC"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-auth0/oidc.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use SSO using OIDC."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-auth0-oidc-2.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-auth0/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSO using OIDC.

> Configure Auth0 as your identity provider for Bifrost Enterprise using OpenID Connect.

## Prerequisites

* An Auth0 account with admin access to create applications
* Bifrost Enterprise deployed and accessible
* Your Bifrost callback URL: https://<your-bifrost-domain>/login (under a server.base_path prefix: https://<your-bifrost-domain>/<prefix>/login; the SSO wizard shows the exact value)
* Bifrost [roles](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md) created for the roles you plan to map

## Step 1: Create a regular web application

1. Open the Auth0 dashboard

Sign in to [manage.auth0.com](https://manage.auth0.com).

In the left navigation, go to Applications → Applications and click Create Application.

Auth0 Applications page with Create Application button highlighted

Applications page - click Create Application to add a new integration.

2. Choose the application type

Give the app a name - e.g. Bifrost OIDC.

Select Regular Web Application and click Create.

3. Open the Settings tab

After creating the app, go to the Settings tab. You will see your app's Domain, Client ID, and Client Secret at the top - keep this tab open as you will need these values later.

Auth0 Bifrost OIDC application Settings tab showing the Basic Information section with Domain, Client ID, and Client Secret

Settings tab - Domain, Client ID, and Client Secret are shown here. Keep this tab open.

4. Configure callback URLs

Still on the Settings tab, scroll down to Application URIs and add your login callback to Allowed Callback URLs:

```
https://<your-bifrost-domain>/login
```

Under a server.base_path prefix, insert it before the path: https://<your-bifrost-domain>/<prefix>/login.

Optionally, to use the Discover Claims feature during Bifrost setup, also add:

```
https://<your-bifrost-domain>/workspace/scim/oauth-discover-callback
```

Under a server.base_path prefix, insert it before the path: https://<your-bifrost-domain>/<prefix>/workspace/scim/oauth-discover-callback.

Discover Claims opens a one-time sign-in popup during configuration so Bifrost can inspect the exact JWT your Auth0 tenant sends - useful for verifying the roles claim is present before you build your attribute mappings. You can skip it and add the URL later if needed.

Auth0 application Settings showing Allowed Callback URLs with the Bifrost login and SCIM discovery endpoints

Allowed Callback URLs - the login callback is required; the discovery callback is optional and only used during initial setup.

Scroll down and click Save Changes.

## Step 1: Create a regular web application (cont. 1)

5. Copy your credentials

Scroll back up to the top of the Settings tab and copy:

* Domain - e.g. your-tenant.us.auth0.com
* Client ID
* Client Secret (click to reveal)

Auth0 Bifrost OIDC application Settings tab showing Domain, Client ID, and Client Secret fields

App credentials - copy Domain, Client ID, and Client Secret. You will need all three when configuring Bifrost.

## Step 2: Add custom claims to the token

Auth0 does not include roles or group memberships in the ID token by default. Use a Post Login Action to inject any attributes you want to map in Bifrost.

In Actions → Triggers → post-login, create a custom action and add the claims you need. For example, to expose Auth0 roles:

```javascript theme={null}
exports.onExecutePostLogin = async (event, api) => {
  const roles = event.authorization?.roles ?? [];
  api.idToken.setCustomClaim('roles', roles);
  api.accessToken.setCustomClaim('roles', roles);
};
```

Auth0 action code editor showing the roles claims in token action

Post Login Action - deploy the action and wire it into the post-login flow between Start and Complete.

You can add any other user metadata the same way - event.user.department, event.user.app_metadata.team, etc. Any claim you set here will be available in Bifrost's Attribute Mapping step.

> [!NOTE]
>
> Using a plain claim name (e.g. roles) keeps the mapping simple. If your org policy requires a URL-namespaced claim (e.g. https://your-domain.com/roles), use the full namespaced string as the claim name in Bifrost's attribute mappings.
