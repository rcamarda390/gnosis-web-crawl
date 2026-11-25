---
title: "Cloudflare ZTNA (Access): Step 1: Create a Cloudflare Access application"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/auth-proxy/cloudflare-ztna.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Cloudflare ZTNA (Access): Step 1: Create a Cloudflare Access application."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-auth-proxy-cloudflare-ztna.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-auth-proxy-cloudflare-ztna-3.md
---

# Cloudflare ZTNA (Access)

> Source: https://docs.getbifrost.ai/enterprise/auth-proxy/cloudflare-ztna.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Cloudflare ZTNA (Access): Step 1: Create a Cloudflare Access application.

## Step 1: Create a Cloudflare Access application

1. Add a self-hosted application

In the Cloudflare Zero Trust dashboard, go to Access controls → Applications, click Create new application, and choose Self-hosted.

Set the application domain to your Bifrost hostname (e.g. bifrost.yourcompany.com) so Access protects the entire dashboard and API surface.

Cloudflare Zero Trust Applications list with the Create new application button highlighted

From Access controls → Applications, click Create new application and choose Self-hosted.

2. Attach your identity provider and access policies

Under the application's Authentication settings, select the identity provider(s) Cloudflare should use to authenticate users. Add Access policies that decide who is allowed through (by email domain, group, IdP claim, etc.).

Only users who pass your Cloudflare Access policies will ever reach Bifrost.

3. Copy the team domain and Application Audience (AUD) tag

You need two values from Cloudflare:

| Value | Where to find it |
| - | - |
| Team domain (issuer) | Your Zero Trust team domain, e.g. https://<team>.cloudflareaccess.com. This is your team's account URL. |
| Application Audience (AUD) tag | Open your application, go to the Additional settings tab, and select AUD tag. Copy the Token value - a long hex string that uniquely identifies this application. |

Cloudflare Access application Additional settings tab showing the Application Audience AUD tag token value

Copy the Application Audience (AUD) tag from the application's Additional settings → AUD tag tab.

## Step 2: Pass through IdP claims (full mode only)

Skip this step if you're using login-only mode.

For full mode, the IdP attributes you map on (groups, roles, department, etc.) must be present in the Cloudflare Access token. In your Cloudflare Access identity provider settings, enable the relevant OIDC / SAML claims and confirm the group or role claim is included in the token Cloudflare issues.

> [!NOTE]
>
> Any claim Cloudflare includes in the Cf-Access-Jwt-Assertion token becomes available for attribute mapping in Bifrost.

## Step 3: Enable the Identity-Aware Proxy in Bifrost

1. Open your provider's configuration

In the Bifrost dashboard, go to Governance → User Provisioning and open the identity provider you want to front with Cloudflare Access. Continue to the Provider Configuration step, where the Identity-Aware Proxy (IAP) section appears.

2. Enable the proxy and select Cloudflare Access

Toggle Identity-Aware Proxy (IAP) on, then set Proxy to Cloudflare Access. The Team domain (issuer) and Application AUD tag fields appear below, along with the Mode selector.

Bifrost Identity-Aware Proxy section with Cloudflare Access selected, showing Mode, Team domain, and Application AUD tag fields

Enable the Identity-Aware Proxy section, choose Cloudflare Access, and fill in the team domain and AUD tag.

3. Choose a mode

Select Login only (authenticate against existing roles) or Full (map roles and teams from the token). See Modes above.

4. Fill in the Cloudflare fields

| Field | Value |
| - | - |
| Team domain (issuer) | Your Cloudflare team domain, e.g. https://<team>.cloudflareaccess.com. Bifrost derives the JWKS endpoint and the Cf-Access-Jwt-Assertion header automatically. |
| Application AUD tag | The Audience tag from your Access application, binding the token to this application. |

The Advanced section lets you override the request header, supply an explicit JWKS URL, or change the identity claim - all optional for Cloudflare Access.

5. Save

Save the provider configuration. Click Verify & Next and complete the wizard.

Identity-Aware Proxy changes on an already-enabled provider - turning IAP on or off, switching the proxy type, or editing the team domain, AUD tag, JWKS, or mode - are hot-reloaded and take effect immediately (and are propagated to peer nodes in a cluster).
