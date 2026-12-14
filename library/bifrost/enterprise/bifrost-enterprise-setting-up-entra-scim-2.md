---
title: "Setup SCIM: Provisioning source"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-entra/scim.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Setup SCIM: Provisioning source."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-scim.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-scim-3.md
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-entra/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Setup SCIM: Provisioning source.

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

## Step 2: Configure Entra provisioning

1. Open the Provisioning tab

In the [Azure Portal](https://portal.azure.com), go to Microsoft Entra ID → Enterprise applications → Bifrost Enterprise.

Open Provisioning. On the Get started tab, click Connect your application under Create configuration.

> [!NOTE]
>
> These steps follow Entra's new provisioning experience. If your tenant still shows the legacy layout, select Get started, set Provisioning Mode to Automatic, and then use the same settings on that one Provisioning page: Admin Credentials for the Tenant URL and Secret Token, Mappings for attribute mappings, and Settings for the scope.

Microsoft Entra provisioning Get started tab with the Create configuration card highlighted

Provisioning Get started tab - Connect your application opens the SCIM connection settings.

2. Set the provisioning mode and credentials

On the Connectivity page, keep Bearer authentication as the authentication method and enter:

| Field | Value |
| - | - |
| Tenant URL | The SCIM Endpoint URL from Step 1, followed by ?aadOptscim062020 |
| Secret Token | The Provisioning Token from Step 1 |

For example, if your SCIM Endpoint URL is https://bifrost.example.com/scim/v2, set the Tenant URL to:

```text theme={null}
https://bifrost.example.com/scim/v2?aadOptscim062020
```

> [!WARNING]
>
> Add ?aadOptscim062020 to the Tenant URL. This flag switches Entra to [SCIM-compliant PATCH requests](https://learn.microsoft.com/en-us/entra/identity/app-provisioning/application-provisioning-config-problem-scim-compatibility).

Click Test connection to verify, then Save. Entra only enables Save after a successful test.

Entra Connectivity page with Tenant URL and Secret token filled in and the Test connection button highlighted

Connectivity - enter the SCIM Endpoint URL as Tenant URL and the Provisioning Token as Secret token, then test the connection.

3. Configure attribute mappings (optional)
