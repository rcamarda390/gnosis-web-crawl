---
title: "Setup SCIM: Step 2: Configure your IdP to push SCIM to Bifrost"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/scim.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Setup SCIM: Step 2: Configure your IdP to push SCIM to Bifrost."
relates_to: ["bifrost-enterprise-setting-up-generic-oidc-scim", "bifrost-enterprise-setting-up-generic-oidc-scim-2", "bifrost-enterprise-setting-up-generic-oidc-scim-4"]
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Setup SCIM: Step 2: Configure your IdP to push SCIM to Bifrost.

## Step 2: Configure your IdP to push SCIM to Bifrost

The exact steps vary by provider. Most SCIM-capable IdPs follow this general pattern:

<Steps>
  <Step title="Find the SCIM or provisioning settings">
    In your IdP admin console, look for:

    * **Provisioning** tab on your application
    * **SCIM** settings in the application integration
    * **Outbound provisioning** or **User sync** settings
  </Step>

  <Step title="Enter the Bifrost SCIM endpoint and token">
    | Setting | Value |
    | - | - |
    | **SCIM Base URL / Tenant URL** | The SCIM Endpoint URL from Step 1 - no trailing slash |
    | **Bearer Token / Secret Token** | The Provisioning Token from Step 1 |
  </Step>

  <Step title="Test the connection">
    Most IdPs provide a **Test Connection** or **Verify Credentials** button. Click it to confirm Bifrost is reachable and the token is valid.
  </Step>

  <Step title="Enable provisioning operations">
    Enable the following operations if available:

    * **Create Users** - provision new users when added in the IdP
    * **Update User Attributes** - sync profile changes to Bifrost
    * **Deactivate Users** - suspend users when deactivated or deleted in the IdP
    * **Push Groups** - sync group memberships so Bifrost team mappings stay current
  </Step>
</Steps>

***

## Step 3: Assign users and groups

<Steps>
  <Step title="Assign users or groups to the application">
    In your IdP, assign the users or groups you want to provision into Bifrost. Only users within the provisioning scope are pushed.

    Changes - new assignments, deactivations, group membership updates - will reflect in Bifrost within the next provisioning cycle. Most IdPs offer an on-demand sync option for immediate provisioning.
  </Step>
</Steps>

***

## Step 4: Verify in Bifrost

Once provisioning is active, confirm everything is syncing correctly:

* **Governance → Users** - provisioned users and their assigned roles
* **Governance → Teams** - teams populated from pushed groups
* **Governance → Business Units** - business units resolved from group or attribute mappings

***

## Bifrost SCIM API reference

| Method | Endpoint | Description |
| - | - | - |
| `GET` | `/scim/v2/Users` | List users |
| `GET` | `/scim/v2/Users/{id}` | Get a user |
| `POST` | `/scim/v2/Users` | Provision a new user |
| `PUT` | `/scim/v2/Users/{id}` | Replace a user |
| `PATCH` | `/scim/v2/Users/{id}` | Update user attributes or status |
| `DELETE` | `/scim/v2/Users/{id}` | Deprovision a user |
| `GET` | `/scim/v2/Groups` | List groups |
| `GET` | `/scim/v2/Groups/{id}` | Get a group |
| `POST` | `/scim/v2/Groups` | Create a group |
| `PUT` | `/scim/v2/Groups/{id}` | Replace a group |
| `PATCH` | `/scim/v2/Groups/{id}` | Update group members |
| `DELETE` | `/scim/v2/Groups/{id}` | Delete a group |

All requests must include an `Authorization: Bearer <token>` header using the Provisioning Token.

***

## How sync works

**Real-time push** - your IdP pushes user and group changes to Bifrost immediately when they occur.

**OIDC session refresh** - every 15 minutes, Bifrost refreshes active OIDC sessions. If a user has been deactivated, their Bifrost session is terminated.

***
