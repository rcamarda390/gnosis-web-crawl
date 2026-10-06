---
title: "SSO using OIDC: Step 3: Configure Claim Mappers (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-keycloak/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 3: Configure Claim Mappers (cont. 1)."
relates_to: ["bifrost-enterprise-setting-up-keycloak-oidc", "bifrost-enterprise-setting-up-keycloak-oidc-2", "bifrost-enterprise-setting-up-keycloak-oidc-4"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-keycloak/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 3: Configure Claim Mappers (cont. 1).

## Step 3: Configure Claim Mappers (cont. 1)

    <Frame caption="Group Membership mapper - Full group path must be On so Bifrost receives paths like /Engineering instead of just Engineering.">
      <img src="https://mintcdn.com/bifrost/t2xGvkL5ieUlU35Z/media/user-provisioning/keycloak/keycloak-groups-mapping.png?fit=max&auto=format&n=t2xGvkL5ieUlU35Z&q=85&s=1feaa7827ac5bd8a187016fb3bb9f8c7" alt="Group Membership mapper form with Name Groups, Token Claim Name groups, Full group path On, and all Add to token toggles On" width="3024" height="1660" data-path="media/user-provisioning/keycloak/keycloak-groups-mapping.png" />
    </Frame>

    <Note>
      Keep **Full group path** enabled. Keycloak sends groups as paths (e.g. `/Engineering`, `/Platform`). Bifrost's `/${*}` wildcard in team mappings extracts the name after the slash automatically - see [Step 5](#step-5-configure-bifrost).
    </Note>
  </Step>

  <Step title="Add the User Realm Role mapper">
    Click **Add mapper** → **By configuration** again.

    Select **User Realm Role** from the list.

    <Frame caption="Select User Realm Role from the mapper list to expose realm roles in the JWT.">
      <img src="https://mintcdn.com/bifrost/t2xGvkL5ieUlU35Z/media/user-provisioning/keycloak/keycloak-realm-role-mapping.png?fit=max&auto=format&n=t2xGvkL5ieUlU35Z&q=85&s=a38d194337b202bc721220a5f057f19a" alt="Keycloak Configure a new mapper dialog with User Realm Role option highlighted" width="3024" height="1660" data-path="media/user-provisioning/keycloak/keycloak-realm-role-mapping.png" />
    </Frame>

    Configure it:

    | Field | Value |
    | - | - |
    | **Name** | `realm_roles` |
    | **Token Claim Name** | `realm_access.roles` |
    | **Claim JSON Type** | String |
    | **Multivalued** | **On** |
    | **Add to ID token** | **On** |
    | **Add to access token** | **On** |

    Click **Save**.

## Step 3: Configure Claim Mappers (cont. 2)

    <Frame caption="User Realm Role mapper - Token Claim Name realm_access.roles matches the dotted path Bifrost uses for role lookup.">
      <img src="https://mintcdn.com/bifrost/t2xGvkL5ieUlU35Z/media/user-provisioning/keycloak/keycloak-realm-role-config.png?fit=max&auto=format&n=t2xGvkL5ieUlU35Z&q=85&s=7bb78955ecdc2494f8ef61015f76bd05" alt="User Realm Role mapper form with Name realm_roles, Token Claim Name realm_access.roles, Multivalued On, and Add to ID and access token enabled" width="3024" height="1660" data-path="media/user-provisioning/keycloak/keycloak-realm-role-config.png" />
    </Frame>
  </Step>
</Steps>

***

## Step 4: Assign Users

In Keycloak, users need to be assigned to the realm roles and groups you plan to map in Bifrost.

* Go to **Users** → select a user → **Role mapping** tab → assign the relevant realm roles (e.g. `realm-admin`, `bifrost-viewer`)
* Go to **Users** → select a user → **Groups** tab → join the relevant groups (e.g. `/Engineering`, `/Platform`)

***
