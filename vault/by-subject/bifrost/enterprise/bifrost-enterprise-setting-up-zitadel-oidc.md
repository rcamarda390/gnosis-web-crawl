---
title: "SSO using OIDC"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-zitadel/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC."
relates_to: ["bifrost-enterprise-setting-up-zitadel-oidc-2"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-zitadel/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC.

> Configure Zitadel (cloud or self-hosted) as your identity provider for Bifrost Enterprise using OpenID Connect.

## Prerequisites

* A Zitadel instance (cloud at `*.zitadel.cloud` or self-hosted) with admin access
* An existing Zitadel **Project** in the organization you want to connect
* Bifrost Enterprise deployed and accessible
* Your Bifrost callback URL: `https://<your-bifrost-domain>/login`
* Bifrost [roles](../rbac) created for the roles you plan to map

***

## Step 1: Create a web application

<Steps>
  <Step title="Add a new application to your project">
    Open the Zitadel Console and go to **Projects → your project → New Application**.

    Give it a name - e.g. `Bifrost OIDC` - and select **Web** as the application type.

    <Frame caption="Create application - name it and select Web as the type.">
      <img src="https://mintcdn.com/bifrost/ygSbDQM0m0mDvLnA/media/user-provisioning/zitadel/zitadel-create-app.png?fit=max&auto=format&n=ygSbDQM0m0mDvLnA&q=85&s=eed38e99aff0df8014ca829ebe76bf61" alt="Zitadel Create Application wizard showing Bifrost OIDC name and Web type selected" width="2164" height="1668" data-path="media/user-provisioning/zitadel/zitadel-create-app.png" />
    </Frame>
  </Step>

  <Step title="Configure redirect URIs">
    On the **Redirect URIs** step, add your login callback to **Redirect URIs**:

    ```
    https://<your-bifrost-domain>/login
    ```

    Optionally, to use the **Discover Claims** feature during Bifrost setup, also add:

    ```
    https://<your-bifrost-domain>/workspace/scim/oauth-discover-callback
    ```

    Discover Claims opens a one-time sign-in popup during configuration so Bifrost can inspect the exact JWT your Zitadel tenant sends - useful for verifying role claims are present before you build your attribute mappings. You can skip it and add the URL later if needed.

    <Frame caption="Redirect URIs - the login callback is required; the discovery callback is optional and only used during initial setup.">
      <img src="https://mintcdn.com/bifrost/ygSbDQM0m0mDvLnA/media/user-provisioning/zitadel/zitadel-redirect-uris.png?fit=max&auto=format&n=ygSbDQM0m0mDvLnA&q=85&s=952d565abbc149e2518a439faa0a4a12" alt="Zitadel application redirect URIs step showing the Bifrost login and discovery callback URLs" width="2164" height="1668" data-path="media/user-provisioning/zitadel/zitadel-redirect-uris.png" />
    </Frame>
  </Step>

## Step 1: Create a web application (cont. 1)

  <Step title="Copy the Client ID">
    After saving, open the application detail page. Copy the **Client ID** shown in the OIDC Settings section.

    <Frame caption="Application OIDC settings - copy the Client ID. You will need it when configuring Bifrost.">
      <img src="https://mintcdn.com/bifrost/ygSbDQM0m0mDvLnA/media/user-provisioning/zitadel/zitadel-client-id.png?fit=max&auto=format&n=ygSbDQM0m0mDvLnA&q=85&s=939a8e9811e55f9a69688e3bf074123c" alt="Zitadel Bifrost OIDC application detail page showing Client ID in the OIDC Settings section" width="2212" height="1668" data-path="media/user-provisioning/zitadel/zitadel-client-id.png" />
    </Frame>
  </Step>
</Steps>

***
