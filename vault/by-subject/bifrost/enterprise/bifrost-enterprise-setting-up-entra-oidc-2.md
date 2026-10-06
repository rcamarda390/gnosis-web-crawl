---
title: "SSO using OIDC: Step 3: Create app roles (optional)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 3: Create app roles (optional)."
relates_to: ["bifrost-enterprise-setting-up-entra-oidc", "bifrost-enterprise-setting-up-entra-oidc-3"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 3: Create app roles (optional).

## Step 3: Create app roles (optional)

<Steps>
  <Step title="Add roles to the app registration">
    <Note>
      This step is optional. App roles are one way to assign Bifrost roles to users, but you can also map any other Entra attribute (e.g. groups, department) instead. Role mapping itself is required.
    </Note>

    In your app registration, go to **App roles** and click **Create app role**.

    Create a role for each Bifrost role you want to use. For example, for the Viewer role:

    | Field | Value |
    | - | - |
    | **Display name** | `Viewer` |
    | **Allowed member types** | Users/Groups |
    | **Value** | `viewer` |
    | **Description** | Viewer role on Bifrost |
    | **State** | Enabled |

    Repeat with `developer` and `admin`.

    <Frame caption="App Roles list - Admin, Developer, and Viewer roles configured for the application.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/entra/entra-oidc-app-roles.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=74e97e78f4001d7984856b477b3b307f" alt="Entra App Roles list showing Admin, Developer, and Viewer roles configured for the Bifrost Enterprise application" width="2912" height="1664" data-path="media/user-provisioning/entra/entra-oidc-app-roles.png" />
    </Frame>
  </Step>
</Steps>

***

## Step 4: Create a client secret

<Steps>
  <Step title="Generate a secret">
    In your app registration, go to **Certificates & secrets** and click **New client secret**.

    | Field | Value |
    | - | - |
    | **Description** | `Bifrost Enterprise Secret` |
    | **Expires** | Choose based on your security policy (e.g. 24 months) |

    Click **Add**.

    <Frame caption="Certificates & secrets - click New client secret and copy the value immediately after saving.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/entra/entra-oidc-client-secret.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=dd358e206d60345a62adfc57937f8b4e" alt="Entra Certificates and secrets page showing the client secret value" width="2912" height="1664" data-path="media/user-provisioning/entra/entra-oidc-client-secret.png" />
    </Frame>

    <Warning>
      Copy the secret **Value** immediately - it is only shown once. Do not copy the Secret ID by mistake.
    </Warning>
  </Step>
</Steps>

***
