---
title: "SSO using OIDC: Step 2: Add custom claims to the token"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-auth0/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 2: Add custom claims to the token."
relates_to: ["bifrost-enterprise-setting-up-auth0-oidc", "bifrost-enterprise-setting-up-auth0-oidc-3"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-auth0/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 2: Add custom claims to the token.

## Step 2: Add custom claims to the token

Auth0 does not include roles or group memberships in the ID token by default. Use a **Post Login Action** to inject any attributes you want to map in Bifrost.

In **Actions → Triggers → post-login**, create a custom action and add the claims you need. For example, to expose Auth0 roles:

```javascript theme={null}
exports.onExecutePostLogin = async (event, api) => {
  const roles = event.authorization?.roles ?? [];
  api.idToken.setCustomClaim('roles', roles);
  api.accessToken.setCustomClaim('roles', roles);
};
```

<Frame caption="Post Login Action - deploy the action and wire it into the post-login flow between Start and Complete.">
  <img src="https://mintcdn.com/bifrost/5PREQmhFMRmsURxQ/media/user-provisioning/auth0/auth0-action-code.png?fit=max&auto=format&n=5PREQmhFMRmsURxQ&q=85&s=4d99ad8aa53d4eba7a94c56a13688cfa" alt="Auth0 action code editor showing the roles claims in token action" width="2910" height="1668" data-path="media/user-provisioning/auth0/auth0-action-code.png" />
</Frame>

You can add any other user metadata the same way - `event.user.department`, `event.user.app_metadata.team`, etc. Any claim you set here will be available in Bifrost's Attribute Mapping step.

<Note>
  Using a plain claim name (e.g. `roles`) keeps the mapping simple. If your org policy requires a URL-namespaced claim (e.g. `https://your-domain.com/roles`), use the full namespaced string as the claim name in Bifrost's attribute mappings.
</Note>

***

## Step 3: Create a Machine-to-Machine app for bulk sync (optional)

<Note>
  This step is only required if you want Bifrost to import users in bulk and sync them in the background every 24 hours. If you only need SSO login, skip this step.
</Note>

<Steps>
  <Step title="Create a Machine-to-Machine application">
    Go to **Applications → Applications** and click **Create Application**.

    Give it a name - e.g. `Bifrost Bulk Sync` - and select **Machine to Machine Application**.

    Click **Create**.
  </Step>

  <Step title="Authorize the Management API">
    On the next screen, select the **Auth0 Management API** and grant the following scopes:

    * `read:users`
    * `read:user_idp_tokens`
    * `read:roles`
    * `read:role_members`

    Click **Authorize**.
  </Step>

  <Step title="Copy the M2M credentials">
    Open the **Settings** tab of your `Bifrost Bulk Sync` app and copy:

    * **Client ID**
    * **Client Secret**

    <Frame caption="Machine-to-Machine app credentials - these are used in Bifrost to authorize background user sync via the Auth0 Management API.">
      <img src="https://mintcdn.com/bifrost/5PREQmhFMRmsURxQ/media/user-provisioning/auth0/auth0-m2m-credentials.png?fit=max&auto=format&n=5PREQmhFMRmsURxQ&q=85&s=15fe61b9f6d20741633a98821a9e9ece" alt="Auth0 Bifrost Bulk Sync Machine to Machine application Settings tab showing Client ID and Client Secret" width="2910" height="1668" data-path="media/user-provisioning/auth0/auth0-m2m-credentials.png" />
    </Frame>
  </Step>
</Steps>

***
