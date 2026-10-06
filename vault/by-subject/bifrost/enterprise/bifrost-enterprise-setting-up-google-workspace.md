---
title: "SSO using OIDC"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-google-workspace.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC."
relates_to: ["bifrost-enterprise-setting-up-google-workspace-2"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-google-workspace.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC.

> Configure Google Workspace as your identity provider for Bifrost Enterprise using OAuth 2.0 / OIDC.

## Prerequisites

* A Google Workspace domain with **Super Admin** access to the Admin console
* A Google Cloud project where you can create OAuth clients and service accounts
* Bifrost Enterprise deployed and accessible
* Your Bifrost callback URL: `https://<your-bifrost-domain>/login`
* Bifrost [roles](../rbac) created for the roles you plan to map

***

## Step 1: Configure the OAuth consent screen

<Steps>
  <Step title="Open the OAuth consent screen">
    In the Google Cloud Console, go to **APIs & Services → OAuth consent screen**.

    <Frame caption="OAuth consent screen - choose Internal for Workspace-only access or External for all Google accounts.">
      <img src="https://mintcdn.com/bifrost/DI7XIVV33XNLaXJJ/media/user-provisioning/gws-apis-and-services.png?fit=max&auto=format&n=DI7XIVV33XNLaXJJ&q=85&s=27806661873c6648ec7f19942abb3141" alt="Google Cloud Console APIs and Services section with OAuth consent screen option highlighted" width="3774" height="1484" data-path="media/user-provisioning/gws-apis-and-services.png" />
    </Frame>

    Choose **Internal** if you only want Workspace users, or **External** otherwise.

    Fill in the **App name**, **support email**, and **developer contact information**.
  </Step>

  <Step title="Add the required scopes">
    Add the following scopes:

    * `openid`
    * `profile`
    * `email`

    Click **Save and Continue**.
  </Step>
</Steps>

***

## Step 2: Create an OAuth client ID

<Steps>
  <Step title="Create a new credential">
    Go to **APIs & Services → Credentials** and click **Create credentials → OAuth client ID**.

    <Frame caption="Create credentials - select OAuth client ID to generate a client for Bifrost.">
      <img src="https://mintcdn.com/bifrost/x9m_tjojcicOh-gd/media/user-provisioning/gws-auth-client-creation.png?fit=max&auto=format&n=x9m_tjojcicOh-gd&q=85&s=d28d93c289004f9245fde524b166593f" alt="Google Cloud Console Create credentials dropdown with OAuth client ID option" width="4368" height="2753" data-path="media/user-provisioning/gws-auth-client-creation.png" />
    </Frame>
  </Step>

  <Step title="Configure the OAuth client">
    Set the following values:

    | Field | Value |
    | - | - |
    | **Application type** | Web application |
    | **Name** | `Bifrost Enterprise` |
    | **Authorized JavaScript origins** | `https://<your-bifrost-domain>` |
    | **Authorized redirect URIs** | `https://<your-bifrost-domain>/login` |

    Click **Create**.
  </Step>

  <Step title="Copy your credentials">
    Copy the **Client ID** and **Client Secret** - you will need them in [Step 5](#step-5-configure-bifrost).
  </Step>
</Steps>

***
