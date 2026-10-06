---
title: "SSO using OIDC: Step 3: Assign Users in Okta"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-okta/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 3: Assign Users in Okta."
relates_to: ["bifrost-enterprise-setting-up-okta-oidc", "bifrost-enterprise-setting-up-okta-oidc-2", "bifrost-enterprise-setting-up-okta-oidc-4"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-okta/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 3: Assign Users in Okta.

## Step 3: Assign Users in Okta

<Steps>
  <Step title="Open the Assignments tab">
    In your Bifrost Enterprise app, go to the **Assignments** tab.

    Click **Assign** → **Assign to People** or **Assign to Groups**.

    <Frame caption="Assigning users or groups to the Bifrost Enterprise application.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-oidc-assignments.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=8ff4617ff18c1230bda898c556c235cd" alt="Assignments tab in the Bifrost Enterprise Okta app with Assign button highlighted" width="3022" height="1586" data-path="media/user-provisioning/okta/okta-oidc-assignments.png" />
    </Frame>
  </Step>

  <Step title="Select users or groups">
    Select the users or groups that should have access to Bifrost and click **Done**.

    <Frame caption="Selecting users or groups to assign to the Bifrost Enterprise application.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-oidc-group-assignment.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=de4ec8b230e8f7ce6505437522649483" alt="Selecting users or groups to assign to the Bifrost Enterprise application" width="3022" height="1586" data-path="media/user-provisioning/okta/okta-oidc-group-assignment.png" />
    </Frame>

    <Note>
      Only users explicitly assigned to the application can authenticate via Okta.
    </Note>
  </Step>
</Steps>

***

## Step 4: Copy Your Credentials

<Steps>
  <Step title="Copy the Client ID and Secret">
    Open the **General** tab of your Bifrost Enterprise app.

    Copy the following - you will need them in Step 5:

    * **Client ID**
    * **Client Secret** (click to reveal)

    <Frame caption="Client ID and Client Secret on the General tab.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-oidc-credentials.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=9331c2ecb47d8f94d39087f85432c3d2" alt="General tab of the Okta app showing Client ID and Client Secret fields" width="3022" height="1586" data-path="media/user-provisioning/okta/okta-oidc-credentials.png" />
    </Frame>
  </Step>

  <Step title="Note your Issuer URL">
    Your issuer URL depends on which authorization server you use:

    | Authorization Server | Issuer URL |
    | - | - |
    | **Org** (default) | `https://<your-tenant>.okta.com` |
    | **Custom** | `https://<your-tenant>.okta.com/oauth2/<server-id>` |
  </Step>

  <Step title="Create an API token (optional)">
    If you want Bifrost to automatically sync users and groups from Okta every 24 hours, you need to create an API token.

    Go to **Security** → **API** → **Tokens** and click **Create token**. Give it a name, then copy the token value - it will only be shown once.

    <Frame caption="Create an API token under Security → API → Tokens.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-oidc-api-token.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=712d63934e7a721972d6d53409f4e059" alt="Security → API → Tokens page in Okta with Create Token button" width="3022" height="1586" data-path="media/user-provisioning/okta/okta-oidc-api-token.png" />
    </Frame>

## Step 4: Copy Your Credentials (cont. 1)

    <Note>
      This background sync runs every 24 hours and reconciles users, roles, and group memberships - catching anything that may have been missed if you also have SCIM set up. You can skip this if you plan to rely on SCIM push alone, but the two work well together.
    </Note>
  </Step>
</Steps>

***
