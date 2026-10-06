---
title: "SSO using OIDC"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC."
relates_to: ["bifrost-enterprise-setting-up-entra-oidc-2"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC.

> Configure Microsoft Entra ID (Azure AD) as your identity provider for Bifrost Enterprise using OpenID Connect.

## Prerequisites

* A Microsoft Azure account with admin access to create app registrations in Entra ID
* Bifrost Enterprise deployed and accessible
* Your Bifrost callback URL: `https://<your-bifrost-domain>/login`

***

## Step 1: Register an application

<Steps>
  <Step title="Open App registrations">
    Sign in to the [Azure Portal](https://portal.azure.com) and navigate to **Microsoft Entra ID** → **App registrations**.

    Click **New registration**.
  </Step>

  <Step title="Fill in the registration form">
    Configure the new registration:

    | Field | Value |
    | - | - |
    | **Name** | `Bifrost SSO` |
    | **Supported account types** | Accounts in this organizational directory only (Single tenant) |
    | **Redirect URI** | Web: `https://<your-bifrost-domain>/login` |

    <Frame caption="New application registration form - enter the app name, account type, and redirect URI.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/entra/entra-oidc-register-app.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=3f2b6210736339d1cb911f10ec71c89f" alt="Register an Application dialog in Microsoft Entra showing name, account type, and redirect URI fields" width="2912" height="1664" data-path="media/user-provisioning/entra/entra-oidc-register-app.png" />
    </Frame>

    Click **Register**.

    <Tip>
      You can add an app icon to make the application easily recognizable. The Bifrost logo is available at `https://www.getmaxim.ai/bifrost/bifrost-logo-only.png`.
    </Tip>
  </Step>

  <Step title="Add the second redirect URI">
    After registering, go to **Authentication** and add a second redirect URI for the attribute discovery flow:

    | URI | Purpose |
    | - | - |
    | `https://<your-bifrost-domain>/login` | OIDC sign-in callback |
    | `https://<your-bifrost-domain>/workspace/scim/oauth-discover-callback` | Attribute discovery callback |

## Step 1: Register an application (cont. 1)

    <Frame caption="Authentication blade - confirm both redirect URIs are listed.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/entra/entra-oidc-redirect-uri.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=d00e41f19883db1cff52c66622abd955" alt="Authentication blade showing the two Bifrost redirect URIs configured" width="2912" height="1664" data-path="media/user-provisioning/entra/entra-oidc-redirect-uri.png" />
    </Frame>
  </Step>
</Steps>

***

## Step 2: Capture app registration information

<Steps>
  <Step title="Copy your Client ID and Tenant ID">
    Navigate to **App registrations → Bifrost SSO → Overview**.

    <Frame caption="App Registration Overview - copy the Application (client) ID and Directory (tenant) ID from the Essentials section.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/entra/entra-oidc-app-overview.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=4a837ad094001fdab3eb13728d27588a" alt="Entra App Registration Overview page showing Application (client) ID and Directory (tenant) ID in the Essentials section" width="2912" height="1664" data-path="media/user-provisioning/entra/entra-oidc-app-overview.png" />
    </Frame>

    | Value | Where to find |
    | - | - |
    | **Application (client) ID** | Overview → Essentials |
    | **Directory (tenant) ID** | Overview → Essentials |
  </Step>
</Steps>

***
