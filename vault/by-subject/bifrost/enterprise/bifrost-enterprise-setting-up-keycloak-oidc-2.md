---
title: "SSO using OIDC: Step 2: Copy Your Client Secret"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-keycloak/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 2: Copy Your Client Secret."
relates_to: ["bifrost-enterprise-setting-up-keycloak-oidc", "bifrost-enterprise-setting-up-keycloak-oidc-3"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-keycloak/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 2: Copy Your Client Secret.

## Step 2: Copy Your Client Secret

<Steps>
  <Step title="Open the Credentials tab">
    Open the **bifrost-oidc** client and go to the **Credentials** tab.

    Copy the **Client Secret** - you will need it in [Step 5](#step-5-configure-bifrost).

    <Frame caption="Credentials tab - copy the Client Secret.">
      <img src="https://mintcdn.com/bifrost/t2xGvkL5ieUlU35Z/media/user-provisioning/keycloak/keycloak-client-config.png?fit=max&auto=format&n=t2xGvkL5ieUlU35Z&q=85&s=2d2da4cfcf36de8f00827f4b97fa87ab" alt="Keycloak Credentials tab showing Client Authenticator set to Client Id and Secret with the Client Secret field" width="3024" height="1660" data-path="media/user-provisioning/keycloak/keycloak-client-config.png" />
    </Frame>
  </Step>
</Steps>

***

## Step 3: Configure Claim Mappers

Keycloak does not include realm roles or full group paths in tokens by default. Add two mappers to the client's dedicated scope.

<Steps>
  <Step title="Open the dedicated scope">
    In the **bifrost-oidc** client, go to the **Client scopes** tab.

    Click on the **bifrost-oidc-dedicated** scope.

    <Frame caption="Client scopes tab - open the dedicated scope to add mappers.">
      <img src="https://mintcdn.com/bifrost/t2xGvkL5ieUlU35Z/media/user-provisioning/keycloak/keycloak-client-scopes.png?fit=max&auto=format&n=t2xGvkL5ieUlU35Z&q=85&s=1ecbab2a0acbe810181a80a7d8ede808" alt="Keycloak Client scopes tab with bifrost-oidc-dedicated scope highlighted" width="3024" height="1660" data-path="media/user-provisioning/keycloak/keycloak-client-scopes.png" />
    </Frame>
  </Step>

  <Step title="Add the Group Membership mapper">
    Click **Add mapper** → **By configuration**.

    <Frame caption="Configure a new mapper - select Group Membership from the list.">
      <img src="https://mintcdn.com/bifrost/t2xGvkL5ieUlU35Z/media/user-provisioning/keycloak/keycloak-configure-new-mapper.png?fit=max&auto=format&n=t2xGvkL5ieUlU35Z&q=85&s=b01318dc936a4b5a854f55eef65aa5b0" alt="Keycloak Configure a new mapper dialog showing mapper type list with Group Membership visible" width="3024" height="1660" data-path="media/user-provisioning/keycloak/keycloak-configure-new-mapper.png" />
    </Frame>

    Select **Group Membership** and configure it:

    | Field | Value |
    | - | - |
    | **Name** | `Groups` |
    | **Token Claim Name** | `groups` |
    | **Full group path** | **On** |
    | **Add to ID token** | **On** |
    | **Add to access token** | **On** |
    | **Add to userinfo** | **On** |

    Click **Save**.
