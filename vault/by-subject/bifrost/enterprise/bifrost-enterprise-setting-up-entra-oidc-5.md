---
title: "SSO using OIDC: Step 9: Configure Bifrost"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 9: Configure Bifrost."
relates_to: ["bifrost-enterprise-setting-up-entra-oidc", "bifrost-enterprise-setting-up-entra-oidc-4", "bifrost-enterprise-setting-up-entra-oidc-6"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 9: Configure Bifrost.

## Step 9: Configure Bifrost

<Steps>
  <Step title="Open User Provisioning and choose Entra">
    In your Bifrost dashboard, go to **Governance** → **User Provisioning**.

    Select **Microsoft Entra** as the identity provider and click **Next**.

    <Frame caption="Select Microsoft Entra from the list of identity providers.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/entra/bifrost-provider-selection.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=e3721f45acc2be08a43941808a0e6f8f" alt="Bifrost Choose Provider screen with Microsoft Entra highlighted" width="2912" height="1664" data-path="media/user-provisioning/entra/bifrost-provider-selection.png" />
    </Frame>
  </Step>

  <Step title="Fill in the provider configuration">
    Enter the credentials you collected in Steps 2 and 4:

    | Field | Value |
    | - | - |
    | **Client ID** | Application (client) ID from Step 2 |
    | **Tenant ID** | Directory (tenant) ID from Step 2 |
    | **Client Secret** | The secret value from Step 4 |
    | **Audience** | Your Client ID (optional, defaults to Client ID) |
    | **App ID URI** | `api://{client-id}` (optional, for v1.0 tokens) |

    Click **Verify & Next** to confirm the connection.
  </Step>

  <Step title="Discover claims">
    On the Attribute Mapping screen, click **Discover Claims**.

    Bifrost opens a sign-in popup - no session is created. Once you authenticate, it returns the exact claims your Entra tenant is sending in the JWT.

    Use this to confirm that the attributes you configured in Steps 3 and 6 - such as `roles` and `groups` - are present before building your mappings.

## Step 9: Configure Bifrost (cont. 1)

    <Frame caption="Discover Claims - shows the exact claims Entra is returning in the JWT, including roles, groups, and any custom attributes.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/entra/bifrost-discover-claims.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=4f114affba20305f931b9d57ac202338" alt="Bifrost Discover Claims screen listing all claims returned by Entra including roles, groups, email, and custom attributes" width="2912" height="1664" data-path="media/user-provisioning/entra/bifrost-discover-claims.png" />
    </Frame>
  </Step>

  <Step title="Set up attribute mappings">
    Use the sections below the claim list to map Entra claim values to Bifrost roles, teams, and business units.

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
