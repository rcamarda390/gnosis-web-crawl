---
title: "Setup SCIM: Step 2: Create a SCIM App in Okta"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Setup SCIM: Step 2: Create a SCIM App in Okta."
relates_to: ["bifrost-enterprise-setting-up-okta-scim", "bifrost-enterprise-setting-up-okta-scim-2", "bifrost-enterprise-setting-up-okta-scim-4"]
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Setup SCIM: Step 2: Create a SCIM App in Okta.

## Step 2: Create a SCIM App in Okta

<Steps>
  <Step title="Browse the App Catalog">
    In the Okta Admin Console, go to **Applications** → **Applications** and click **Browse App Catalog**.

    <Frame caption="Click Browse App Catalog from the Applications page.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-browse-app-catalog.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=99e36c2f82090ad2d338d87dbcbc6afa" alt="Okta Applications page with Browse App Catalog button highlighted" width="3024" height="1588" data-path="media/user-provisioning/okta/okta-browse-app-catalog.png" />
    </Frame>
  </Step>

  <Step title="Add the SCIM 2.0 Test App">
    Search for **SCIM 2.0 Test App (Header Auth)** and add it.

    <Frame caption="Select SCIM 2.0 Test App (Header Auth) from the catalog.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-choose-scim-header-auth.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=df7e17eecec54f7e9102533dc3d8df9b" alt="Okta App Catalog search results with SCIM 2.0 Test App (Header Auth) highlighted" width="3024" height="1590" data-path="media/user-provisioning/okta/okta-choose-scim-header-auth.png" />
    </Frame>

    Name the app `Bifrost SCIM` (or any label you prefer). On the sign-on options screen, skip everything and click **Done** - this app is used for SCIM provisioning only, not authentication.
  </Step>
</Steps>

***

## Step 3: Configure the SCIM App

<Steps>
  <Step title="Connect the app to Bifrost">
    Open the **Bifrost SCIM** app and go to the **Provisioning** tab.

    Click **Configure API Integration**, check **Enable API Integration**, and enter:

    * **SCIM 2.0 Base URL**: the SCIM Endpoint URL from [Step 1](#step-1-enable-scim-in-bifrost)
    * **API Token**: the Provisioning Token from [Step 1](#step-1-enable-scim-in-bifrost)

    Click **Test API Credentials** to verify the connection, then **Save**.

    <Frame caption="Enter the SCIM Endpoint URL and Provisioning Token from Bifrost to connect the app.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-scim-provisioning-setup.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=16376272fe4785f414f11e64363e9178" alt="Okta SCIM app Configure API Integration dialog with Base URL and API Token fields filled in" width="3024" height="1590" data-path="media/user-provisioning/okta/okta-scim-provisioning-setup.png" />
    </Frame>
  </Step>

  <Step title="Enable provisioning actions">
    Still under the **Provisioning** tab, go to **To App** and enable:

    * **Create Users**
    * **Update User Attributes**
    * **Deactivate Users**

    Click **Save**.

    <Frame caption="Provisioning → To App - enable Create Users, Update User Attributes, and Deactivate Users.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-scim-provisioning-to-app.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=2213652297b6da3ad02ad72802731017" alt="Okta Provisioning To App section with Create Users, Update User Attributes, and Deactivate Users enabled" width="3024" height="1590" data-path="media/user-provisioning/okta/okta-scim-provisioning-to-app.png" />
    </Frame>
  </Step>

  <Step title="Add custom attributes (optional)">
    Skip this step if you only need to sync standard user fields (name, email, groups).
