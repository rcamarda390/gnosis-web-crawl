---
title: "SSO using OIDC"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-okta/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC."
relates_to: ["bifrost-enterprise-setting-up-okta-oidc-2"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-okta/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC.

> Configure Okta as your identity provider for Bifrost Enterprise using OpenID Connect.

## Prerequisites

* An Okta account with admin access to create applications
* Bifrost Enterprise deployed and accessible
* Your Bifrost callback URL: `https://<your-bifrost-domain>/login`

***

## Step 1: Create an OIDC App

<Steps>
  <Step title="Open the Okta admin console">
    Sign in to `https://<your-tenant>-admin.okta.com`.

    In the left navigation, go to **Applications** → **Applications** and click **Create App Integration**.

    <Frame caption="Open Applications from the left nav of the Okta admin console.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-oidc-applications.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=9fbf9c04fb656b8b4947954bc3af29b5" alt="Okta admin console left nav with Applications → Applications highlighted" width="2908" height="1678" data-path="media/user-provisioning/okta/okta-oidc-applications.png" />
    </Frame>
  </Step>

  <Step title="Select the app type">
    In the dialog that appears, set:

    * **Sign-in method**: OIDC – OpenID Connect
    * **Application type**: Web Application

    Click **Next**.

    <Frame caption="Select OIDC – Web Application.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-oidc-create-app.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=2f9fef7b57e8f40d2b882e7c080be667" alt="Create App Integration dialog with OIDC – OpenID Connect and Web Application selected" width="3024" height="1678" data-path="media/user-provisioning/okta/okta-oidc-create-app.png" />
    </Frame>
  </Step>

  <Step title="Fill in the app settings">
    Give the app a name - e.g. `Bifrost Enterprise`.

    Under **Grant type**, enable **Authorization Code** only.

    In **Sign-in redirect URIs**, add:

    ```
    https://<your-bifrost-domain>/login
    ```

    Optionally, to use claim discovery during setup, also add:

    ```
    https://<your-bifrost-domain>/workspace/scim/oauth-discover-callback
    ```

## Step 1: Create an OIDC App (cont. 1)

    <Frame caption="New Web App Integration settings.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-oidc-app-settings.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=20cc5868a85ee0cc8ed4ea45f910f9d6" alt="New Web App Integration form showing app name, grant type, redirect URIs, and assignment settings" width="3022" height="1586" data-path="media/user-provisioning/okta/okta-oidc-app-settings.png" />
    </Frame>

    Under **Assignments**, select **Skip group assignment for now**.

    Click **Save**.
  </Step>
</Steps>

***
