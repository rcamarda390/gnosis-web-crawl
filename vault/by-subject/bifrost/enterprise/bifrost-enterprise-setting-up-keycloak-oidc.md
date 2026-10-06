---
title: "SSO using OIDC"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-keycloak/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC."
relates_to: ["bifrost-enterprise-setting-up-keycloak-oidc-2"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-keycloak/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC.

> Configure Keycloak as your identity provider for Bifrost Enterprise using OpenID Connect.

## Prerequisites

* A running Keycloak server (self-hosted or cloud) with admin access to a realm
* Bifrost Enterprise deployed and accessible
* Your Bifrost callback URL: `https://<your-bifrost-domain>/login`

***

## Step 1: Create an OIDC Client

<Steps>
  <Step title="Open the Clients list">
    In the Keycloak Admin Console, select your realm from the top-left dropdown.

    Go to **Clients** in the left nav and click **Create client**.

    <Frame caption="The Clients list - click Create client to start.">
      <img src="https://mintcdn.com/bifrost/t2xGvkL5ieUlU35Z/media/user-provisioning/keycloak/keycloak-create-client.png?fit=max&auto=format&n=t2xGvkL5ieUlU35Z&q=85&s=3cc912951088baccfd6cee5bf91fb38e" alt="Keycloak Admin Console Clients list with Create client button highlighted" width="3024" height="1660" data-path="media/user-provisioning/keycloak/keycloak-create-client.png" />
    </Frame>
  </Step>

  <Step title="Fill in General settings">
    Set the following fields:

    * **Client type**: OpenID Connect
    * **Client ID**: `bifrost-oidc` (or any identifier you prefer)
    * **Name**: `Bifrost`

    Click **Next**.

    <Frame caption="General settings - set Client type to OpenID Connect and provide a Client ID.">
      <img src="https://mintcdn.com/bifrost/t2xGvkL5ieUlU35Z/media/user-provisioning/keycloak/keycloak-client-creation.png?fit=max&auto=format&n=t2xGvkL5ieUlU35Z&q=85&s=3352416f4fd1b94fc32267f3848407f9" alt="Keycloak Create client General settings form with Client type OpenID Connect, Client ID bifrost-oidc, and Name Bifrost" width="3024" height="1660" data-path="media/user-provisioning/keycloak/keycloak-client-creation.png" />
    </Frame>
  </Step>

  <Step title="Configure Capability config">
    On the **Capability config** step, enable:

    * **Client authentication** - makes this a confidential client and generates a client secret
    * **Standard flow** - enables Authorization Code login
    * **Service accounts roles** - required for Bifrost to call the Keycloak Admin REST API for background user sync

    Leave all other toggles at their defaults. Click **Next**.
  </Step>

  <Step title="Configure Login settings">
    Set your redirect URIs:

## Step 1: Create an OIDC Client (cont. 1)

    * **Root URL**: `https://<your-bifrost-domain>`
    * **Valid redirect URIs**: `https://<your-bifrost-domain>/login`

    Optionally, to use Discover Claims during setup, also add:

    ```
    https://<your-bifrost-domain>/workspace/scim/oauth-discover-callback
    ```

    Click **Save**.

    <Frame caption="Login settings - add your Bifrost login URL and optionally the Discover Claims callback URI.">
      <img src="https://mintcdn.com/bifrost/t2xGvkL5ieUlU35Z/media/user-provisioning/keycloak/keycloak-login-settings.png?fit=max&auto=format&n=t2xGvkL5ieUlU35Z&q=85&s=0be8ee68688e97e26561ca784f8cd3eb" alt="Keycloak Login settings form with Root URL, Valid redirect URIs showing the Bifrost login and oauth-discover-callback URLs" width="3024" height="1660" data-path="media/user-provisioning/keycloak/keycloak-login-settings.png" />
    </Frame>
  </Step>

  <Step title="Grant Admin REST API permissions to the service account">
    The client is now saved. Open it and go to the **Service accounts roles** tab.

    Click **Assign role**, filter by `realm-management`, and assign:

    | Role | Required |
    | - | - |
    | `view-users` | Required - lets Bifrost list and import users |
    | `view-realm` | Recommended - enables group and role listing |
    | `query-groups` | Optional - needed for group-based import filters |

    These permissions power the **Sync Users from Keycloak** import flow in [Optional Next Steps](#optional-next-steps).
  </Step>
</Steps>

***
