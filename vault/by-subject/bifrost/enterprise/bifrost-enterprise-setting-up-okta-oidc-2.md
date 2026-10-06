---
title: "SSO using OIDC: Step 2: Configure Claim Attributes"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-okta/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 2: Configure Claim Attributes."
relates_to: ["bifrost-enterprise-setting-up-okta-oidc", "bifrost-enterprise-setting-up-okta-oidc-3"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-okta/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 2: Configure Claim Attributes.

## Step 2: Configure Claim Attributes

<Steps>
  <Step title="Open the Sign On tab">
    In your Bifrost Enterprise app, go to the **Sign On** tab.

    <Frame caption="Sign On tab in the Okta app settings.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-app-settings-signon.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=3381918cc00c28961504e07d6fbbabcc" alt="Sign On tab in the Okta app settings" width="3022" height="854" data-path="media/user-provisioning/okta/okta-app-settings-signon.png" />
    </Frame>

    Scroll down to find the token claims section. This is where you control what attributes Okta includes in the JWT token sent to Bifrost.

    <Frame caption="Token claims - each row is a claim Okta will include in the JWT. <br/> The Value column uses an Okta expression to pull from the user profile in the above example (e.g. user.division)">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-token-claims.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=25dd1b1283b2c2c2f93505a0df6ab2cf" alt="Token claims table showing claim names, value expressions, and group filter configuration" width="2910" height="1668" data-path="media/user-provisioning/okta/okta-token-claims.png" />
    </Frame>

    Any attribute you add here is available in Bifrost for role, team, or business unit mappings.

    You can use an [Okta expression](https://help.okta.com/oie/en-us/content/topics/apps/federated-claims-overview.html) to derive or transform values:

    ```
    user.department
    user.profileUrl != null ? user.profileUrl : "default"
    ```
  </Step>

  <Step title="Add a groups claim">
    To sync group membership, add a groups claim under the OpenID Connect ID Token section. Set:

    * **Claim name**: `groups`
    * **Value type**: Groups
    * **Filter**: Matches regex `.*` (or a tighter prefix like `bifrost-.*`)

    Click **Save**.

## Step 2: Configure Claim Attributes (cont. 1)

    <Note>
      This path works for the **Org Authorization Server** and adds the claim to ID tokens only. If you are using a **Custom Authorization Server**, expand the section below instead.
    </Note>

    <Accordion title="Using a Custom Authorization Server">
      Use this path when Bifrost is configured with a **Custom Authorization Server**. This adds the groups claim through your authorization server and supports both ID and access tokens.

      1. Navigate to **Security** → **API** → **Authorization Servers**
      2. Select your authorization server (e.g. `default`)

      <Frame caption="Authorization Servers list in the Okta Security API settings.">
        <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-api-custom-oauth.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=60310846715333efebf28b90cecc7917" alt="Authorization Servers list under Security → API in the Okta admin console" width="2912" height="1670" data-path="media/user-provisioning/okta/okta-api-custom-oauth.png" />
      </Frame>

      3. Go to the **Claims** tab and click **Add Claim**
      4. Configure the claim:

      | Field | Value |
      | - | - |
      | **Name** | `groups` |
      | **Include in token type** | ID Token, Always |
      | **Value type** | Groups |
      | **Filter** | Matches regex `.*` (or a prefix like `bifrost-.*`) |
      | **Include in** | Any scope |

      <Frame caption="Add Claim dialog configured for the groups claim on a Custom Authorization Server.">
        <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-api-custom-claim-oauth.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=ff4a6c572d1de6023d137656ebc701c5" alt="Add Claim dialog configured for the groups claim on a Custom Authorization Server" width="2912" height="1670" data-path="media/user-provisioning/okta/okta-api-custom-claim-oauth.png" />
      </Frame>

## Step 2: Configure Claim Attributes (cont. 2)

      5. Click **Create**
    </Accordion>
  </Step>
</Steps>

***
