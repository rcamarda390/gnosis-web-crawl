---
title: "SSO using OIDC"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC."
relates_to: ["bifrost-enterprise-setting-up-generic-oidc-oidc-2"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC.

> Configure any standard OpenID Connect provider as your identity provider for Bifrost Enterprise.

This guide applies to any identity provider that implements the OpenID Connect (OIDC) standard - including PingIdentity, ForgeRock, OneLogin, JumpCloud, CyberArk Identity, and others not covered by a dedicated Bifrost guide.

## Prerequisites

* An OIDC-capable identity provider with admin access
* Bifrost Enterprise deployed and accessible
* Your Bifrost callback URL: `https://<your-bifrost-domain>/login`
* The ability to create a **confidential** (client secret) OAuth 2.0 application in your IdP
* Bifrost [roles](../rbac) created for the roles you plan to map

***

## Step 1: Create an OIDC application in your IdP

<Steps>
  <Step title="Register a new application">
    In your identity provider's admin console, create a new application. Look for options like **Create App Integration**, **Add Application**, **New Application**, or **Register Client**.

    Choose a type that matches the **Authorization Code** flow with a server-side callback - typically **Web Application** or **Regular Web Application** with a **Confidential** client. Avoid **SPA** or **Native** types.
  </Step>

  <Step title="Configure redirect URIs">
    Set the following URIs in your IdP:

    | Field | Value |
    | - | - |
    | **Redirect / Callback URI** | `https://<your-bifrost-domain>/login` |
    | **Discovery callback URI** | `https://<your-bifrost-domain>/workspace/scim/oauth-discover-callback` |
    | **Logout / Sign-out URI** | `https://<your-bifrost-domain>` (optional) |

    Save the application.
  </Step>
</Steps>

***

## Step 2: Configure token claims

<Steps>
  <Step title="Ensure the required scopes are requested">
    Your application must request the following OAuth scopes:

    * `openid` - required for OIDC
    * `profile` - provides `name`, `given_name`, `family_name`
    * `email` - provides the user's email address
    * `offline_access` - provides a refresh token for session maintenance (if supported)
  </Step>

  <Step title="Include group or role claims">
    For role and team mapping to work, your IdP must include group memberships or role values in the ID token.

    | Provider type | How to add group/role claims |
    | - | - |
    | **Okta / Auth0** | Add a groups claim in the app settings or via an Action |
    | **Keycloak / Zitadel** | Enable project/realm role claims in token settings |
    | **LDAP-backed IdPs** | Map LDAP group attributes to OIDC claims |
    | **Generic OIDC** | Use your provider's claim mapping or transformation rules |

    Any claim present in the ID token is available for mapping in Bifrost.
  </Step>
</Steps>

***

## Step 3: Copy your credentials

<Steps>
  <Step title="Note the Issuer URL, Client ID, and Client Secret">
    From your application settings, copy:

    | Value | Where to find |
    | - | - |
    | **Issuer URL** | Also called OIDC Issuer or Authorization Server URL. Must match the `iss` claim in the JWT. |
    | **Client ID** | Application ID or Client ID |
    | **Client Secret** | Application secret (confidential clients only) |

    The issuer URL typically looks like `https://auth.company.com` or `https://auth.company.com/realms/my-realm`. Bifrost uses it to discover endpoints via `<issuer>/.well-known/openid-configuration`.
  </Step>
</Steps>

***

## Step 4: Assign users

<Steps>
  <Step title="Grant users access to the application">
    In your IdP, assign the users or groups that should be able to log in to Bifrost:

    * **Explicit assignment** - add users directly to the application
    * **Group-based access** - assign a group; all members get access
    * **Policy-based** - configure an access policy

    Only users explicitly granted access can authenticate via Bifrost.
  </Step>
</Steps>

***
