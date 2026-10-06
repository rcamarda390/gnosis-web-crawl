---
title: "SSO using OIDC: Step 4: Configure Bifrost (cont. 2)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-auth0/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 4: Configure Bifrost (cont. 2)."
relates_to: ["bifrost-enterprise-setting-up-auth0-oidc", "bifrost-enterprise-setting-up-auth0-oidc-3"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-auth0/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 4: Configure Bifrost (cont. 2).

## Step 4: Configure Bifrost (cont. 2)

    * Use a specific value (e.g. `platform`) to map that exact claim value to a named Bifrost business unit
    * Use `${*}` to extract a substring as the business unit name - e.g. `Bifrost Playground: ${*} BU` matches `Bifrost Playground: Alpha BU` and creates business unit **Alpha**
    * When a rule matches, the resolved business unit is assigned to the user. All matching rules apply, so a user can belong to several business units at once
    * A business unit you assign by hand is never removed by a sync, and one granted from a claim stays even if that claim later stops appearing - remove it by hand or change the mapping

    <Frame caption="Attribute Mapping - map the roles claim values from Auth0 to Bifrost roles, and optionally map groups to teams and business units.">
      <img src="https://mintcdn.com/bifrost/5PREQmhFMRmsURxQ/media/user-provisioning/auth0/bifrost-attribute-mapping.png?fit=max&auto=format&n=5PREQmhFMRmsURxQ&q=85&s=6be39cb72d45b0422c55b81ab172ce5d" alt="Bifrost Attribute Mapping screen showing role mappings (roles = Engineering → Admin, roles = Marketing → Viewer) and team mapping with wildcard" width="2910" height="1668" data-path="media/user-provisioning/auth0/bifrost-attribute-mapping.png" />
    </Frame>

    Click **Next** when done.
  </Step>

  <Step title="Review and enable">
    Review your full configuration on the final screen - connection details, attribute mappings, and SCIM provisioning status - then click **Save & Enable**.

## Step 4: Configure Bifrost (cont. 3)

    <Frame caption="Review & Enable - confirm your Auth0 connection details and attribute mappings before activating the provider.">
      <img src="https://mintcdn.com/bifrost/5PREQmhFMRmsURxQ/media/user-provisioning/auth0/bifrost-review-enable.png?fit=max&auto=format&n=5PREQmhFMRmsURxQ&q=85&s=169d0f44a3cec51fd5831451fff2fb2e" alt="Bifrost Review and Enable screen showing Auth0 domain, Client ID, and attribute mappings summary" width="2910" height="1668" data-path="media/user-provisioning/auth0/bifrost-review-enable.png" />
    </Frame>

    <Warning>
      Restart your Bifrost server after enabling for the changes to take effect.
    </Warning>
  </Step>
</Steps>

***

## Troubleshooting

**User is not redirected to Auth0** - verify the provider is enabled in Bifrost and the server was restarted after saving. Confirm the Auth0 Domain has no trailing slash in the Bifrost config.

**`Callback URL mismatch`** - the redirect URI in Bifrost must exactly match one of the **Allowed Callback URLs** in Auth0. Check for protocol, trailing slash, and path differences.

**`roles` claim not appearing in Discover Claims** - confirm the Post Login Action is deployed (not just saved as draft) and is connected to the Login flow. Open the Action editor and click **Deploy** if the status shows **Draft**.

**Roles not assigned after login** - confirm the user has an Auth0 role assigned under **User Management → Users → Roles** tab. Only roles from Auth0's built-in role system are populated by the action code above - custom claims from other sources need a modified action.

**`invalid_token` or audience mismatch** - leave the **Audience** field blank in Bifrost, or set it to match the `aud` claim in the JWT (typically the Auth0 Client ID).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
