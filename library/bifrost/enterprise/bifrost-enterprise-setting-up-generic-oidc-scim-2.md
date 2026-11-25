---
title: "Setup SCIM: Provisioning source"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/scim.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Setup SCIM: Provisioning source."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-generic-oidc-scim.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-generic-oidc-scim-3.md
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Setup SCIM: Provisioning source.

## Provisioning source

The provider configuration includes a Provisioning source setting that controls whether IdP login claims still provision users, or whether SCIM is the sole source of truth:

Provisioning source dropdown showing SCIM and login claims (default) and SCIM only - ignore login claims options

The Provisioning source setting in the provider configuration - choose between SCIM and login claims (default) or SCIM only.

| Option | Config value | Behavior |
| - | - | - |
| SCIM and login claims (default) | both | Both SCIM and IdP login / token-refresh claims create and update users, roles, teams, and business units. |
| SCIM only - ignore login claims | scim | SCIM is the sole source of truth. OIDC claims will be ignored and will never create or update users from claims - new users must be pushed by SCIM. At login, a user is admitted only if what SCIM last pushed for them resolves to a role, even if they already hold one; anyone SCIM hasn't pushed yet is denied. |

Choose SCIM only when provisioning must be fully controlled by your IdP's SCIM app and login-time claim changes should never alter membership. Leave it on the default SCIM and login claims if users are also provisioned just-in-time on first login.

This maps to the claimsSyncMode config key (both or scim) and is inert when SCIM Provisioning is disabled - claims always sync then.

## Step 2: Configure your IdP to push SCIM to Bifrost

The exact steps vary by provider. Most SCIM-capable IdPs follow this general pattern:

1. Find the SCIM or provisioning settings

In your IdP admin console, look for:

* Provisioning tab on your application
* SCIM settings in the application integration
* Outbound provisioning or User sync settings

2. Enter the Bifrost SCIM endpoint and token

| Setting | Value |
| - | - |
| SCIM Base URL / Tenant URL | The SCIM Endpoint URL from Step 1 - no trailing slash |
| Bearer Token / Secret Token | The Provisioning Token from Step 1 |

3. Test the connection

Most IdPs provide a Test Connection or Verify Credentials button. Click it to confirm Bifrost is reachable and the token is valid.

4. Enable provisioning operations

Enable the following operations if available:

* Create Users - provision new users when added in the IdP
* Update User Attributes - sync profile changes to Bifrost
* Deactivate Users - suspend users when deactivated or deleted in the IdP
* Push Groups - sync group memberships so Bifrost team mappings stay current

## Step 3: Assign users and groups

1. Assign users or groups to the application

In your IdP, assign the users or groups you want to provision into Bifrost. Only users within the provisioning scope are pushed.

Changes - new assignments, deactivations, group membership updates - will reflect in Bifrost within the next provisioning cycle. Most IdPs offer an on-demand sync option for immediate provisioning.

## Step 4: Verify in Bifrost

Once provisioning is active, confirm everything is syncing correctly:

* Governance → Users - provisioned users and their assigned roles
* Governance → Teams - teams populated from pushed groups
* Governance → Business Units - business units resolved from group or attribute mappings

## Bifrost SCIM API reference

| Method | Endpoint | Description |
| - | - | - |
| GET | /scim/v2/Users | List users |
| GET | /scim/v2/Users/{id} | Get a user |
| POST | /scim/v2/Users | Provision a new user |
| PUT | /scim/v2/Users/{id} | Replace a user |
| PATCH | /scim/v2/Users/{id} | Update user attributes or status |
| DELETE | /scim/v2/Users/{id} | Deprovision a user |
| GET | /scim/v2/Groups | List groups |
| GET | /scim/v2/Groups/{id} | Get a group |
| POST | /scim/v2/Groups | Create a group |
| PUT | /scim/v2/Groups/{id} | Replace a group |
| PATCH | /scim/v2/Groups/{id} | Update group members |
| DELETE | /scim/v2/Groups/{id} | Delete a group |

All requests must include an Authorization: Bearer <token> header using the Provisioning Token.
