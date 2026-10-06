---
title: "SSO using OIDC"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-auth0/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC."
relates_to: ["bifrost-enterprise-setting-up-auth0-oidc-2"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-auth0/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC.

> Configure Auth0 as your identity provider for Bifrost Enterprise using OpenID Connect.

## Prerequisites

* An Auth0 account with admin access to create applications
* Bifrost Enterprise deployed and accessible
* Your Bifrost callback URL: `https://<your-bifrost-domain>/login`
* Bifrost [roles](../rbac) created for the roles you plan to map

***

## Step 1: Create a regular web application

<Steps>
  <Step title="Open the Auth0 dashboard">
    Sign in to [manage.auth0.com](https://manage.auth0.com).

    In the left navigation, go to **Applications → Applications** and click **Create Application**.

    <Frame caption="Applications page - click Create Application to add a new integration.">
      <img src="https://mintcdn.com/bifrost/5PREQmhFMRmsURxQ/media/user-provisioning/auth0/auth0-applications.png?fit=max&auto=format&n=5PREQmhFMRmsURxQ&q=85&s=cd8b3aacd6e3733812189fc0f6eb2818" alt="Auth0 Applications page with Create Application button highlighted" width="2916" height="1682" data-path="media/user-provisioning/auth0/auth0-applications.png" />
    </Frame>
  </Step>

  <Step title="Choose the application type">
    Give the app a name - e.g. `Bifrost OIDC`.

    Select **Regular Web Application** and click **Create**.
  </Step>

  <Step title="Open the Settings tab">
    After creating the app, go to the **Settings** tab. You will see your app's **Domain**, **Client ID**, and **Client Secret** at the top - keep this tab open as you will need these values later.

    <Frame caption="Settings tab - Domain, Client ID, and Client Secret are shown here. Keep this tab open.">
      <img src="https://mintcdn.com/bifrost/5PREQmhFMRmsURxQ/media/user-provisioning/auth0/auth0-app-settings.png?fit=max&auto=format&n=5PREQmhFMRmsURxQ&q=85&s=45385404176536814b8587cb77e4dd33" alt="Auth0 Bifrost OIDC application Settings tab showing the Basic Information section with Domain, Client ID, and Client Secret" width="2910" height="1664" data-path="media/user-provisioning/auth0/auth0-app-settings.png" />
    </Frame>
  </Step>

  <Step title="Configure callback URLs">
    Still on the **Settings** tab, scroll down to **Application URIs** and add your login callback to **Allowed Callback URLs**:

    ```
    https://<your-bifrost-domain>/login
    ```

    Optionally, to use the **Discover Claims** feature during Bifrost setup, also add:

## Step 1: Create a regular web application (cont. 1)

    ```
    https://<your-bifrost-domain>/workspace/scim/oauth-discover-callback
    ```

    Discover Claims opens a one-time sign-in popup during configuration so Bifrost can inspect the exact JWT your Auth0 tenant sends - useful for verifying the `roles` claim is present before you build your attribute mappings. You can skip it and add the URL later if needed.

    <Frame caption="Allowed Callback URLs - the login callback is required; the discovery callback is optional and only used during initial setup.">
      <img src="https://mintcdn.com/bifrost/5PREQmhFMRmsURxQ/media/user-provisioning/auth0/auth0-callback-urls.png?fit=max&auto=format&n=5PREQmhFMRmsURxQ&q=85&s=8b6b49316c598ec2eb2bdeb6f08c04d7" alt="Auth0 application Settings showing Allowed Callback URLs with the Bifrost login and SCIM discovery endpoints" width="2916" height="1682" data-path="media/user-provisioning/auth0/auth0-callback-urls.png" />
    </Frame>

    Scroll down and click **Save Changes**.
  </Step>

  <Step title="Copy your credentials">
    Scroll back up to the top of the **Settings** tab and copy:

    * **Domain** - e.g. `your-tenant.us.auth0.com`
    * **Client ID**
    * **Client Secret** (click to reveal)

    <Frame caption="App credentials - copy Domain, Client ID, and Client Secret. You will need all three when configuring Bifrost.">
      <img src="https://mintcdn.com/bifrost/5PREQmhFMRmsURxQ/media/user-provisioning/auth0/auth0-app-credentials.png?fit=max&auto=format&n=5PREQmhFMRmsURxQ&q=85&s=e791a7e22e957714b3fc22aee690af55" alt="Auth0 Bifrost OIDC application Settings tab showing Domain, Client ID, and Client Secret fields" width="2910" height="1664" data-path="media/user-provisioning/auth0/auth0-app-credentials.png" />
    </Frame>
  </Step>
</Steps>

***
