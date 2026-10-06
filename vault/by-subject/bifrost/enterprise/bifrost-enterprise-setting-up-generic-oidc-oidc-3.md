---
title: "SSO using OIDC: Step 5: Configure Bifrost (cont. 2)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 5: Configure Bifrost (cont. 2)."
relates_to: ["bifrost-enterprise-setting-up-generic-oidc-oidc", "bifrost-enterprise-setting-up-generic-oidc-oidc-2", "bifrost-enterprise-setting-up-generic-oidc-oidc-4"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 5: Configure Bifrost (cont. 2).

## Step 5: Configure Bifrost (cont. 2)

    Click **Discover endpoints** to auto-fill the authorize, token, and userinfo endpoints from your issuer's discovery document. Then click **Verify & Next**.

    <Frame caption="Provider Configuration - enter your OIDC issuer URL and client credentials, then Discover endpoints to validate.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/generic-oidc/bifrost-provider-config.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=2734f4e7522ba3fe5d6bba1250f44835" alt="Bifrost Provider Configuration form showing Issuer URL, discovered endpoints, Client ID, Client Secret, and optional Audience fields" width="2912" height="1664" data-path="media/user-provisioning/generic-oidc/bifrost-provider-config.png" />
    </Frame>
  </Step>

  <Step title="Discover claims">
    On the Attribute Mapping screen, click **Discover Claims** to fetch live claims from your IdP.

    Bifrost opens a sign-in popup - no session is created. Once you authenticate, it returns the exact claims your IdP is sending in the JWT. Use this to confirm which attributes - groups, roles, department, or custom claims - are present before building your mappings.

    <Frame caption="Discover Claims - shows all claims the IdP is returning in the JWT so you can reference exact names when building mappings.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/generic-oidc/bifrost-discover-claims.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=81b945ffbaf7f318e142a8b008cee4e4" alt="Bifrost Discover Claims screen listing all claims returned by the generic OIDC provider" width="2912" height="1664" data-path="media/user-provisioning/generic-oidc/bifrost-discover-claims.png" />
    </Frame>

    <Note>
      If **Discover Claims** fails, confirm your IdP is configured to allow the `openid`, `profile`, and `email` scopes and that the discovery callback URI is registered.
    </Note>
  </Step>

## Step 5: Configure Bifrost (cont. 3)

  <Step title="Set up attribute mappings">
    Use the sections below the claim list to map IdP claim values to Bifrost roles, teams, and business units.

    **Attribute-to-Role Mappings**

    Map a claim value to a Bifrost role. All matching rules are evaluated. If several rules match, Bifrost picks one using your chosen resolution strategy:

    * **The role with the most permissions** (default)
    * **The first matching role, by list order** (drag rows to set priority)

    If no rule matches, login is denied.

    **Attribute-to-Team Mappings**

    Map a claim value to a Bifrost team. All matching rules apply.

    * Use a specific value (e.g. `engineering`) to map that exact claim value to a named team
    * Use `*` to sync the claim value directly as the team name
    * Use `${*}` to extract part of the string - e.g. `/${*}` matches `/Engineering` and creates team **Engineering**

    **Attribute-to-Business Unit Mappings**

    Same wildcard support as team mappings. When a rule matches, the resolved business unit is assigned to the user, and all matching rules apply, so a user can belong to several business units at once.

    <Frame caption="Attribute Mapping - configure role, team, and business unit rules based on the claims your IdP sends.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/generic-oidc/bifrost-attribute-setup.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=1e935badc0c73bef883d5472682c7858" alt="Bifrost Attribute Mapping screen showing role and team mapping rules configured for the generic OIDC provider" width="2912" height="1664" data-path="media/user-provisioning/generic-oidc/bifrost-attribute-setup.png" />
    </Frame>

    <Note>
      Setting a value to `*` maps the claim value directly as the entity name. Value comparisons are case-insensitive.
    </Note>

    Click **Next** when done.
  </Step>
