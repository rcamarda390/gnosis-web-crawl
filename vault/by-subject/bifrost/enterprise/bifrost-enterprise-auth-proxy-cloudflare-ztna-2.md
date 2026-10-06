---
title: "Cloudflare ZTNA (Access): Step 1: Create a Cloudflare Access application"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/auth-proxy/cloudflare-ztna.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Cloudflare ZTNA (Access): Step 1: Create a Cloudflare Access application."
relates_to: ["bifrost-enterprise-auth-proxy-cloudflare-ztna", "bifrost-enterprise-auth-proxy-cloudflare-ztna-3"]
---

# Cloudflare ZTNA (Access)

> Source: https://docs.getbifrost.ai/enterprise/auth-proxy/cloudflare-ztna.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Cloudflare ZTNA (Access): Step 1: Create a Cloudflare Access application.

## Step 1: Create a Cloudflare Access application

<Steps>
  <Step title="Add a self-hosted application">
    In the Cloudflare **Zero Trust** dashboard, go to **Access controls** → **Applications**, click **Create new application**, and choose **Self-hosted**.

    Set the application domain to your Bifrost hostname (e.g. `bifrost.yourcompany.com`) so Access protects the entire dashboard and API surface.

    <Frame caption="From Access controls → Applications, click Create new application and choose Self-hosted.">
      <img src="https://mintcdn.com/bifrost/hV90Y-pEs9tTYi2N/media/user-provisioning/auth-proxy/cloudflare-add-application.png?fit=max&auto=format&n=hV90Y-pEs9tTYi2N&q=85&s=f09eb490e818328dca87beb91179f206" alt="Cloudflare Zero Trust Applications list with the Create new application button highlighted" width="2912" height="1666" data-path="media/user-provisioning/auth-proxy/cloudflare-add-application.png" />
    </Frame>
  </Step>

  <Step title="Attach your identity provider and access policies">
    Under the application's **Authentication** settings, select the identity provider(s) Cloudflare should use to authenticate users. Add **Access policies** that decide who is allowed through (by email domain, group, IdP claim, etc.).

    Only users who pass your Cloudflare Access policies will ever reach Bifrost.
  </Step>

  <Step title="Copy the team domain and Application Audience (AUD) tag">
    You need two values from Cloudflare:

    | Value | Where to find it |
    | - | - |
    | **Team domain (issuer)** | Your Zero Trust team domain, e.g. `https://<team>.cloudflareaccess.com`. This is your team's account URL. |
    | **Application Audience (AUD) tag** | Open your application, go to the **Additional settings** tab, and select **AUD tag**. Copy the **Token** value - a long hex string that uniquely identifies this application. |

## Step 1: Create a Cloudflare Access application (cont. 1)

    <Frame caption="Copy the Application Audience (AUD) tag from the application's Additional settings → AUD tag tab.">
      <img src="https://mintcdn.com/bifrost/hV90Y-pEs9tTYi2N/media/user-provisioning/auth-proxy/cloudflare-aud-tag.png?fit=max&auto=format&n=hV90Y-pEs9tTYi2N&q=85&s=ae58c1d1b8411d264c35c7d5c0b6e238" alt="Cloudflare Access application Additional settings tab showing the Application Audience AUD tag token value" width="2914" height="1666" data-path="media/user-provisioning/auth-proxy/cloudflare-aud-tag.png" />
    </Frame>
  </Step>
</Steps>

***

## Step 2: Pass through IdP claims (full mode only)

Skip this step if you're using **login-only** mode.

For **full** mode, the IdP attributes you map on (groups, roles, department, etc.) must be present in the Cloudflare Access token. In your Cloudflare Access identity provider settings, enable the relevant OIDC / SAML claims and confirm the group or role claim is included in the token Cloudflare issues.

<Note>
  Any claim Cloudflare includes in the `Cf-Access-Jwt-Assertion` token becomes available for attribute mapping in Bifrost.
</Note>

***
