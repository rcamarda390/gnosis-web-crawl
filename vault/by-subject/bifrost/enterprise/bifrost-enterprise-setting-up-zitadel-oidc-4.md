---
title: "SSO using OIDC: Step 6: Configure Bifrost"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-zitadel/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 6: Configure Bifrost."
relates_to: ["bifrost-enterprise-setting-up-zitadel-oidc", "bifrost-enterprise-setting-up-zitadel-oidc-3", "bifrost-enterprise-setting-up-zitadel-oidc-5"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-zitadel/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 6: Configure Bifrost.

## Step 6: Configure Bifrost

<Steps>
  <Step title="Open User Provisioning and choose Zitadel">
    In your Bifrost dashboard, go to **Governance** → **User Provisioning**.

    Select **Zitadel** as the identity provider and click **Next**.

    <Frame caption="Choose Provider - select Zitadel from the list of supported identity providers.">
      <img src="https://mintcdn.com/bifrost/ygSbDQM0m0mDvLnA/media/user-provisioning/zitadel/bifrost-choose-provider.png?fit=max&auto=format&n=ygSbDQM0m0mDvLnA&q=85&s=dfe235d4a7820c7cd902f7ad27948986" alt="Bifrost Choose Provider screen with Zitadel highlighted" width="2914" height="1668" data-path="media/user-provisioning/zitadel/bifrost-choose-provider.png" />
    </Frame>
  </Step>

  <Step title="Fill in the provider configuration">
    Enter the credentials you collected in the steps above:

    | Field | Value |
    | - | - |
    | **Domain** | Your Zitadel host, e.g. `my-instance.zitadel.cloud` or `auth.company.com` (no scheme, no path) |
    | **Project ID** | Project ID from Step 2 |
    | **Client ID** | Web Application Client ID from Step 1 |
    | **Audience** | Optional access-token audience override |
    | **Service Account Client ID** | From Step 5 (optional - bulk sync only) |
    | **Service Account Client Secret** | From Step 5 (optional - bulk sync only) |

    Click **Verify & Next** to confirm the connection.

    <Frame caption="Provider Configuration - enter your Zitadel domain, Project ID, Client ID, and service account credentials, then verify the connection.">
      <img src="https://mintcdn.com/bifrost/ygSbDQM0m0mDvLnA/media/user-provisioning/zitadel/zitadel-provider-config.png?fit=max&auto=format&n=ygSbDQM0m0mDvLnA&q=85&s=d737eac897633451c29a659317a57500" alt="Bifrost Provider Configuration form for Zitadel showing Domain, Project ID, Client ID, and Service Account fields with connection verified" width="2914" height="1668" data-path="media/user-provisioning/zitadel/zitadel-provider-config.png" />
    </Frame>
  </Step>

## Step 6: Configure Bifrost (cont. 1)

  <Step title="Discover claims">
    On the Attribute Mapping screen, click **Discover Claims**.

    Bifrost opens a sign-in popup - no session is created.

    Once you authenticate, it returns the exact claims your Zitadel tenant is sending in the JWT - including project roles, groups, and any custom metadata. Use this to confirm the `urn:zitadel:iam:org:project:roles` claim is present before building your mappings.
  </Step>

  <Step title="Set up attribute mappings">
    Use the sections below the claim list to map Zitadel claim values to Bifrost roles, teams, and business units.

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
