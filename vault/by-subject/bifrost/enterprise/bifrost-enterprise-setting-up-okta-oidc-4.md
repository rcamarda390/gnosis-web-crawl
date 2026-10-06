---
title: "SSO using OIDC: Step 5: Configure Bifrost"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-okta/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 5: Configure Bifrost."
relates_to: ["bifrost-enterprise-setting-up-okta-oidc", "bifrost-enterprise-setting-up-okta-oidc-3", "bifrost-enterprise-setting-up-okta-oidc-5"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-okta/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 5: Configure Bifrost.

## Step 5: Configure Bifrost

<Steps>
  <Step title="Open User Provisioning and choose Okta">
    In your Bifrost dashboard, go to **Governance** → **User Provisioning**.

    Select **Okta** as the identity provider and click **Next**.

    <Frame caption="Select Okta from the list of identity providers.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/bifrost-provider-selection.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=9c3c094dfad424fb235c0b2dd0723514" alt="Bifrost Choose Provider screen with Okta selected" width="3022" height="1586" data-path="media/user-provisioning/okta/bifrost-provider-selection.png" />
    </Frame>
  </Step>

  <Step title="Fill in the provider configuration">
    Enter the credentials you copied in Step 4:

    * **Issuer URL**: your Okta issuer URL
    * **Authorization Server**: Org or Custom - match your Okta setup
    * **Client ID**: from the Okta app General tab
    * **Client Secret**: from the Okta app General tab
    * **Audience**: required only for Custom Authorization Server
    * **API Token**: optional - paste the token from Step 4 if you want 24-hour background sync

    Click **Verify & Next** to confirm the connection.

    <Frame caption="Provider Configuration - enter your Okta credentials and verify the connection.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/bifrost-okta-provider-config.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=1dd97a10969b169d493a2fa610b8a7ca" alt="Bifrost Provider Configuration form with Issuer URL, Authorization Server, Client ID, Client Secret, and API Token fields" width="3022" height="1586" data-path="media/user-provisioning/okta/bifrost-okta-provider-config.png" />
    </Frame>
  </Step>

  <Step title="Discover claims">
    On the Attribute Mapping screen, click **Discover Claims**.

    Bifrost opens a sign-in popup - no session is created.

## Step 5: Configure Bifrost (cont. 1)

    Once you authenticate, it returns the exact claims your Okta tenant is sending in the JWT.

    Use this to confirm that the attributes you set up in [Step 2](#step-2-configure-claim-attributes) - such as `groups`, `department`, or `division` - are present before building your mappings.

    <Frame caption="Discover Claims shows the exact claims Okta is returning for your user, including groups and any custom profile attributes.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/bifrost-discover-claims.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=323fd6916d491fa74ce04830a1dc48d9" alt="Bifrost Discover Claims screen listing all claims returned by Okta including groups, email, and custom attributes" width="3024" height="1590" data-path="media/user-provisioning/okta/bifrost-discover-claims.png" />
    </Frame>
  </Step>

  <Step title="Set up attribute mappings">
    Use the sections below the claim list to map Okta claim values to Bifrost roles, teams, and business units.

    **Attribute-to-Role Mappings**

    Map a claim value to a Bifrost role. All matching rules are evaluated. If several rules match, Bifrost picks one using your chosen resolution strategy:

    * **The role with the most permissions** (default)
    * **The first matching role, by list order** (drag rows to set priority)

    If no rule matches, no role is assigned and login is denied.

    **Attribute-to-Team Mappings**

    Map a claim value to a Bifrost team. All matching rules apply.

    * Use a specific value (e.g. `engineering`) to map that exact claim value to a named Bifrost team
    * Use `*` as the value to sync the claim value directly as the team name
    * Use `${*}` to extract part of the string - e.g. `Bifrost Playground: ${*} Team` matches `Bifrost Playground: Alpha Team` and creates team **Alpha**

    **Attribute-to-Business Unit Mappings**

    Same wildcard support as team mappings.
