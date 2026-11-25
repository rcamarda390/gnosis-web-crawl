---
title: "SSO using OIDC"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-keycloak/oidc.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use SSO using OIDC."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-keycloak-oidc-2.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-keycloak/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSO using OIDC.

> Configure Keycloak as your identity provider for Bifrost Enterprise using OpenID Connect.

## Prerequisites

* A running Keycloak server (self-hosted or cloud) with admin access to a realm
* Bifrost Enterprise deployed and accessible
* Your Bifrost callback URL: https://<your-bifrost-domain>/login (under a server.base_path prefix: https://<your-bifrost-domain>/<prefix>/login; the SSO wizard shows the exact value)

## Step 1: Create an OIDC Client

1. Open the Clients list

In the Keycloak Admin Console, select your realm from the top-left dropdown.

Go to Clients in the left nav and click Create client.

Keycloak Admin Console Clients list with Create client button highlighted

The Clients list - click Create client to start.

2. Fill in General settings

Set the following fields:

* Client type: OpenID Connect
* Client ID: bifrost-oidc (or any identifier you prefer)
* Name: Bifrost

Click Next.

Keycloak Create client General settings form with Client type OpenID Connect, Client ID bifrost-oidc, and Name Bifrost

General settings - set Client type to OpenID Connect and provide a Client ID.

3. Configure Capability config

On the Capability config step, enable:

* Client authentication - makes this a confidential client and generates a client secret
* Standard flow - enables Authorization Code login
* Service accounts roles - required for Bifrost to call the Keycloak Admin REST API for background user sync

Leave all other toggles at their defaults. Click Next.

4. Configure Login settings

Set your redirect URIs:

* Root URL: https://<your-bifrost-domain>
* Valid redirect URIs: https://<your-bifrost-domain>/login (or https://<your-bifrost-domain>/<prefix>/login under a server.base_path)

Optionally, to use Discover Claims during setup, also add:

```
https://<your-bifrost-domain>/workspace/scim/oauth-discover-callback
```

Under a server.base_path prefix, insert it before the path: https://<your-bifrost-domain>/<prefix>/workspace/scim/oauth-discover-callback.

Click Save.

Keycloak Login settings form with Root URL, Valid redirect URIs showing the Bifrost login and oauth-discover-callback URLs

Login settings - add your Bifrost login URL and optionally the Discover Claims callback URI.

5. Grant Admin REST API permissions to the service account

The client is now saved. Open it and go to the Service accounts roles tab.

Click Assign role, filter by realm-management, and assign:

## Step 1: Create an OIDC Client (cont. 1)

| Role | Required |
| - | - |
| view-users | Required - lets Bifrost list and import users |
| view-realm | Recommended - enables group and role listing |
| query-groups | Optional - needed for group-based import filters |

These permissions power the Sync Users from Keycloak import flow in Optional Next Steps.

## Step 2: Copy Your Client Secret

1. Open the Credentials tab

Open the bifrost-oidc client and go to the Credentials tab.

Copy the Client Secret - you will need it in Step 5.

Keycloak Credentials tab showing Client Authenticator set to Client Id and Secret with the Client Secret field

Credentials tab - copy the Client Secret.
