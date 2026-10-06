---
title: "SSO using OIDC: Step 5: Configure API permissions (optional - bulk sync only)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 5: Configure API permissions (optional - bulk sync only)."
relates_to: ["bifrost-enterprise-setting-up-entra-oidc", "bifrost-enterprise-setting-up-entra-oidc-2", "bifrost-enterprise-setting-up-entra-oidc-4"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 5: Configure API permissions (optional - bulk sync only).

## Step 5: Configure API permissions (optional - bulk sync only)

<Note>
  This step is only required if you plan to use **bulk user sync** (importing users via the User Provisioning page). For standard OIDC login, skip this step - role and team mappings are evaluated from the JWT at login time.
</Note>

<Steps>
  <Step title="Add the required permissions">
    In your app registration, go to **API permissions** and click **Add a permission → Microsoft Graph**.

    Add the following **Delegated** permissions:

    * `openid`, `profile`, `email`, `offline_access`, `User.Read`

    Add the following **Application** permissions:

    * `User.Read.All`, `GroupMember.Read.All`, `Group.Read.All`
    * `Application.Read.All` - needed to read the app role catalog during bulk sync
    * `AppRoleAssignment.ReadWrite.All` - needed to read each user's app role assignments

    <Frame caption="API permissions - Delegated and Application permissions granted with admin consent.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/entra/entra-oidc-api-permissions.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=cfdef37d0beadf3ea9e0c3ce300bb096" alt="Entra API permissions page showing all configured Delegated and Application permissions for Microsoft Graph" width="2912" height="1664" data-path="media/user-provisioning/entra/entra-oidc-api-permissions.png" />
    </Frame>

    <Warning>
      Permission **type** matters: `openid`, `profile`, `email`, `offline_access`, and `User.Read` must be **Delegated**, while the remaining five must be **Application**. The same name can appear under both types - adding the wrong one will cause failures even though the permission appears granted.
    </Warning>
  </Step>

  <Step title="Grant admin consent">
    Click **Grant admin consent for \[Your Organization]**.

    Without admin consent, Application permissions are not effective even though they appear in the list.
  </Step>
</Steps>

***

## Step 6: Configure token claims

<Steps>
  <Step title="Add a groups claim">
    <Note>
      If you prefer to configure claims via the App Manifest JSON in Step 7, you can skip this step - the manifest overrides UI-based token configuration.
    </Note>

    In your app registration, go to **Token configuration** and click **Add groups claim**.

    Select **Security groups** or **Groups assigned to the application**, enable **ID** and **Access** token types, and click **Add**.

    <Frame caption="Token configuration - groups claim added for ID and Access tokens.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/entra/entra-oidc-token-configuration.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=7696910b37a183811c678aede97fbaaa" alt="Token configuration page showing the groups claim configured for ID, Access, and SAML tokens" width="2912" height="1664" data-path="media/user-provisioning/entra/entra-oidc-token-configuration.png" />
    </Frame>

    <Note>
      If you configure claims via the **Manifest** editor instead, also set `"requestedAccessTokenVersion": 2` (or `"accessTokenAcceptedVersion": 2` for legacy registrations) and `"groupMembershipClaims": "ApplicationGroup"` to restrict the groups claim to only app-assigned groups.
    </Note>
  </Step>
</Steps>

***
