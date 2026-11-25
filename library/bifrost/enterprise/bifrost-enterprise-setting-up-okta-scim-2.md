---
title: "Setup SCIM: Provisioning source"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Setup SCIM: Provisioning source."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-scim.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-scim-3.md
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Setup SCIM: Provisioning source.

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

## Step 2: Create a SCIM App in Okta

1. Browse the App Catalog

In the Okta Admin Console, go to Applications → Applications and click Browse App Catalog.

Okta Applications page with Browse App Catalog button highlighted

Click Browse App Catalog from the Applications page.

2. Add the SCIM 2.0 Test App

Search for SCIM 2.0 Test App (Header Auth) and add it.

Okta App Catalog search results with SCIM 2.0 Test App (Header Auth) highlighted

Select SCIM 2.0 Test App (Header Auth) from the catalog.

Name the app Bifrost SCIM (or any label you prefer). On the sign-on options screen, skip everything and click Done - this app is used for SCIM provisioning only, not authentication.

## Step 3: Configure the SCIM App

1. Connect the app to Bifrost

Open the Bifrost SCIM app and go to the Provisioning tab.

Click Configure API Integration, check Enable API Integration, and enter:

* SCIM 2.0 Base URL: the SCIM Endpoint URL from Step 1
* API Token: the Provisioning Token from Step 1

Click Test API Credentials to verify the connection, then Save.

Okta SCIM app Configure API Integration dialog with Base URL and API Token fields filled in

Enter the SCIM Endpoint URL and Provisioning Token from Bifrost to connect the app.

2. Enable provisioning actions

Still under the Provisioning tab, go to To App and enable:

* Create Users
* Update User Attributes
* Deactivate Users

Click Save.

Okta Provisioning To App section with Create Users, Update User Attributes, and Deactivate Users enabled

Provisioning → To App - enable Create Users, Update User Attributes, and Deactivate Users.

3. Add custom attributes (optional)

Skip this step if you only need to sync standard user fields (name, email, groups).
