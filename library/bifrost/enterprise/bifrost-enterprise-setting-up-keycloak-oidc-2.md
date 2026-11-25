---
title: "SSO using OIDC: Step 3: Configure Claim Mappers"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-keycloak/oidc.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use SSO using OIDC: Step 3: Configure Claim Mappers."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-keycloak-oidc.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-keycloak-oidc-3.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-keycloak/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSO using OIDC: Step 3: Configure Claim Mappers.

## Step 3: Configure Claim Mappers

Keycloak does not include realm roles or full group paths in tokens by default. Add two mappers to the client's dedicated scope.

1. Open the dedicated scope

In the bifrost-oidc client, go to the Client scopes tab.

Click on the bifrost-oidc-dedicated scope.

Keycloak Client scopes tab with bifrost-oidc-dedicated scope highlighted

Client scopes tab - open the dedicated scope to add mappers.

2. Add the Group Membership mapper

Click Add mapper → By configuration.

Keycloak Configure a new mapper dialog showing mapper type list with Group Membership visible

Configure a new mapper - select Group Membership from the list.

Select Group Membership and configure it:

| Field | Value |
| - | - |
| Name | Groups |
| Token Claim Name | groups |
| Full group path | On |
| Add to ID token | On |
| Add to access token | On |
| Add to userinfo | On |

Click Save.

Group Membership mapper form with Name Groups, Token Claim Name groups, Full group path On, and all Add to token toggles On

Group Membership mapper - Full group path must be On so Bifrost receives paths like /Engineering instead of just Engineering.

> [!NOTE]
>
> Keep Full group path enabled. Keycloak sends groups as paths (e.g. /Engineering, /Platform). Bifrost's /${*} wildcard in team mappings extracts the name after the slash automatically - see Step 5.

3. Add the User Realm Role mapper

Click Add mapper → By configuration again.

Select User Realm Role from the list.

Keycloak Configure a new mapper dialog with User Realm Role option highlighted

Select User Realm Role from the mapper list to expose realm roles in the JWT.

Configure it:

| Field | Value |
| - | - |
| Name | realm_roles |
| Token Claim Name | realm_access.roles |
| Claim JSON Type | String |
| Multivalued | On |
| Add to ID token | On |
| Add to access token | On |

Click Save.

## Step 3: Configure Claim Mappers (cont. 1)

User Realm Role mapper form with Name realm\_roles, Token Claim Name realm\_access.roles, Multivalued On, and Add to ID and access token enabled

User Realm Role mapper - Token Claim Name realm\_access.roles matches the dotted path Bifrost uses for role lookup.

## Step 4: Assign Users

In Keycloak, users need to be assigned to the realm roles and groups you plan to map in Bifrost.

* Go to Users → select a user → Role mapping tab → assign the relevant realm roles (e.g. realm-admin, bifrost-viewer)
* Go to Users → select a user → Groups tab → join the relevant groups (e.g. /Engineering, /Platform)
