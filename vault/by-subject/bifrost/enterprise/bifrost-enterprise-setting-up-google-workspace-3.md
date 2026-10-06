---
title: "SSO using OIDC: Step 5: Configure Bifrost"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-google-workspace.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 5: Configure Bifrost."
relates_to: ["bifrost-enterprise-setting-up-google-workspace", "bifrost-enterprise-setting-up-google-workspace-2", "bifrost-enterprise-setting-up-google-workspace-4"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-google-workspace.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 5: Configure Bifrost.

## Step 5: Configure Bifrost

<Steps>
  <Step title="Open User Provisioning and choose Google Workspace">
    In your Bifrost dashboard, go to **Governance** → **User Provisioning**.

    Select **Google Workspace** as the identity provider and click **Next**.
  </Step>

  <Step title="Fill in the provider configuration">
    <Frame caption="Provider Configuration - enter your Google OAuth credentials and optional service account details.">
      <img src="https://mintcdn.com/bifrost/DI7XIVV33XNLaXJJ/media/user-provisioning/gws-form.png?fit=max&auto=format&n=DI7XIVV33XNLaXJJ&q=85&s=ccc17b8ffbd69fd68e423584b421f06c" alt="Bifrost Provider Configuration form for Google Workspace showing Domain, Client ID, Client Secret, and service account fields" width="2868" height="4702" data-path="media/user-provisioning/gws-form.png" />
    </Frame>

    | Field | Value |
    | - | - |
    | **Domain** | Your Google Workspace primary domain (e.g. `company.com`) |
    | **Client ID** | OAuth Client ID from Step 2 |
    | **Client Secret** | OAuth Client Secret from Step 2 |
    | **Audience** | Optional override - defaults to Client ID |
    | **Admin Email** | Admin user to impersonate for Directory API (Step 4) |
    | **Service Account Source** | Paste JSON / Environment variable / File path |

    Click **Verify & Next** to confirm the connection.
  </Step>

  <Step title="Discover claims">
    On the Attribute Mapping screen, click **Discover Claims**.

    Bifrost opens a sign-in popup - no session is created.

    Once you authenticate, it returns the exact claims your Google tenant is sending in the JWT.

    Use this to confirm which attributes (e.g. `hd` for hosted domain, `email`, `groups`) are present before building your mappings.
  </Step>

  <Step title="Set up attribute mappings">
    Use the sections below the claim list to map Google claim values to Bifrost roles, teams, and business units.

    **Attribute-to-Role Mappings**

## Step 5: Configure Bifrost (cont. 1)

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

    * Use a specific value (e.g. `platform`) to map that exact claim value to a named Bifrost business unit
    * Use `${*}` to extract a substring as the business unit name - e.g. `Bifrost Playground: ${*} BU` matches `Bifrost Playground: Alpha BU` and creates business unit **Alpha**
    * When a rule matches, the resolved business unit is assigned to the user. All matching rules apply, so a user can belong to several business units at once
    * A business unit you assign by hand is never removed by a sync, and one granted from a claim stays even if that claim later stops appearing - remove it by hand or change the mapping
