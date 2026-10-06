---
title: "SSO using OIDC: Step 4: Configure Bifrost"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-auth0/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 4: Configure Bifrost."
relates_to: ["bifrost-enterprise-setting-up-auth0-oidc", "bifrost-enterprise-setting-up-auth0-oidc-2", "bifrost-enterprise-setting-up-auth0-oidc-4"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-auth0/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 4: Configure Bifrost.

## Step 4: Configure Bifrost

<Steps>
  <Step title="Open User Provisioning and choose Auth0">
    In your Bifrost dashboard, go to **Governance** → **User Provisioning**.

    Select **Auth0** as the identity provider and click **Next**.

    <Frame caption="Choose Provider - select Auth0 from the list of supported identity providers.">
      <img src="https://mintcdn.com/bifrost/5PREQmhFMRmsURxQ/media/user-provisioning/auth0/bifrost-choose-provider.png?fit=max&auto=format&n=5PREQmhFMRmsURxQ&q=85&s=d826646dde4e57c63695a58bf359902c" alt="Bifrost Choose Provider screen with Auth0 highlighted" width="2910" height="1668" data-path="media/user-provisioning/auth0/bifrost-choose-provider.png" />
    </Frame>
  </Step>

  <Step title="Fill in the provider configuration">
    Enter the credentials you collected in Steps 1 and 3:

    | Field | Value |
    | - | - |
    | **Domain** | Your Auth0 domain, e.g. `your-tenant.us.auth0.com` |
    | **Client ID** | From the `Bifrost OIDC` app Settings tab |
    | **Client Secret** | From the `Bifrost OIDC` app Settings tab |
    | **M2M Client ID** | From the `Bifrost Bulk Sync` app (optional) |
    | **M2M Client Secret** | From the `Bifrost Bulk Sync` app (optional) |

    Click **Verify & Next** to confirm the connection.
  </Step>

  <Step title="Discover claims">
    On the Attribute Mapping screen, click **Discover Claims**.

    Bifrost opens a sign-in popup - no session is created. Once you authenticate, it returns the exact claims your Auth0 tenant is sending in the JWT.

    Confirm that the `roles` claim is present and contains the expected values before building your mappings.

## Step 4: Configure Bifrost (cont. 1)

    <Frame caption="Discover Claims - authenticate once to see the exact JWT claims Auth0 sends, including the roles claim added by your Post Login Action.">
      <img src="https://mintcdn.com/bifrost/5PREQmhFMRmsURxQ/media/user-provisioning/auth0/bifrost-discover-claims.png?fit=max&auto=format&n=5PREQmhFMRmsURxQ&q=85&s=54e15f75fe2e5d0cd4d3d30f885f4dcb" alt="Bifrost Discover Claims screen showing all claims returned by Auth0 including email, roles, and standard OIDC fields" width="2910" height="1668" data-path="media/user-provisioning/auth0/bifrost-discover-claims.png" />
    </Frame>
  </Step>

  <Step title="Set up attribute mappings">
    Use the sections below the claim list to map Auth0 claim values to Bifrost roles, teams, and business units.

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
