---
title: "Setup SCIM"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Setup SCIM."
relates_to: ["bifrost-enterprise-setting-up-okta-scim-2"]
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Setup SCIM.

> Enable real-time user and group provisioning from Okta to Bifrost Enterprise using SCIM 2.0.

SCIM (System for Cross-domain Identity Management) keeps Bifrost in sync with Okta in real time - new users are provisioned, deactivated users are suspended, and group memberships are updated without waiting for the next login or background sync.

<Note>
  Complete [SSO using OIDC](./oidc) before setting up SCIM. Okta does not support SCIM on a custom OIDC app, so SCIM runs as a **separate** app alongside your existing OIDC integration.
</Note>

***

## Step 1: Enable SCIM in Bifrost

<Steps>
  <Step title="Open your Okta provider">
    In your Bifrost dashboard, go to **Governance** → **User Provisioning** and open your configured Okta provider.

    <Frame caption="The Okta provider dashboard showing your connection details and attribute mappings.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/bifrost-provider-setting.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=cb767653c96453f674a12975a4a9a88f" alt="Bifrost Okta provider dashboard showing connection details and attribute mappings" width="2916" height="1672" data-path="media/user-provisioning/okta/bifrost-provider-setting.png" />
    </Frame>
  </Step>

  <Step title="Enable SCIM provisioning">
    Click the settings icon to open **Provider Configuration**.

    Toggle on **Enable SCIM Provisioning** and click **Save & Enable**.

    <Frame caption="Enable SCIM Provisioning in Provider Configuration - the SCIM endpoint URL and token are generated after saving.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/bifrost-enable-scim.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=90e7821fe9fdbdea01fb95b3637e79d5" alt="Bifrost Provider Configuration with Enable SCIM Provisioning toggle turned on" width="2916" height="1674" data-path="media/user-provisioning/okta/bifrost-enable-scim.png" />
    </Frame>
  </Step>

  <Step title="Copy the SCIM credentials">
    After saving, Bifrost shows a **Setup Complete** dialog with:

    * **SCIM Endpoint URL** - the base URL Okta will send provisioning requests to
    * **Provisioning Token** - the bearer token Okta uses to authenticate

    Copy both values now - you will need them in [Step 3](#step-3-configure-the-scim-app).

## Step 1: Enable SCIM in Bifrost (cont. 1)

    <Frame caption="Setup Complete dialog showing the SCIM Endpoint URL and Provisioning Token.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/bifrost-scim-provisioning-token-dialog.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=fb4b9436ccfe183c09819ea4d3995baf" alt="Bifrost Setup Complete dialog displaying the SCIM Endpoint URL and one-time Provisioning Token" width="2916" height="1674" data-path="media/user-provisioning/okta/bifrost-scim-provisioning-token-dialog.png" />
    </Frame>

    <Warning>
      The provisioning token is only shown once. Store it somewhere safe before closing this dialog. You can always rotate it later, but the previous token will immediately become invalid.
    </Warning>
  </Step>
</Steps>

***
