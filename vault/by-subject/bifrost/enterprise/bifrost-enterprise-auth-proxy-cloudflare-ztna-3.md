---
title: "Cloudflare ZTNA (Access): Step 3: Enable the Identity-Aware Proxy in Bifrost"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/auth-proxy/cloudflare-ztna.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Cloudflare ZTNA (Access): Step 3: Enable the Identity-Aware Proxy in Bifrost."
relates_to: ["bifrost-enterprise-auth-proxy-cloudflare-ztna", "bifrost-enterprise-auth-proxy-cloudflare-ztna-2", "bifrost-enterprise-auth-proxy-cloudflare-ztna-4"]
---

# Cloudflare ZTNA (Access)

> Source: https://docs.getbifrost.ai/enterprise/auth-proxy/cloudflare-ztna.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Cloudflare ZTNA (Access): Step 3: Enable the Identity-Aware Proxy in Bifrost.

## Step 3: Enable the Identity-Aware Proxy in Bifrost

<Steps>
  <Step title="Open your provider's configuration">
    In the Bifrost dashboard, go to **Governance** → **User Provisioning** and open the identity provider you want to front with Cloudflare Access. Continue to the **Provider Configuration** step, where the **Identity-Aware Proxy (IAP)** section appears.
  </Step>

  <Step title="Enable the proxy and select Cloudflare Access">
    Toggle **Identity-Aware Proxy (IAP)** on, then set **Proxy** to **Cloudflare Access**. The **Team domain (issuer)** and **Application AUD tag** fields appear below, along with the **Mode** selector.

    <Frame caption="Enable the Identity-Aware Proxy section, choose Cloudflare Access, and fill in the team domain and AUD tag.">
      <img src="https://mintcdn.com/bifrost/hV90Y-pEs9tTYi2N/media/user-provisioning/auth-proxy/bifrost-cloudflare-iap.png?fit=max&auto=format&n=hV90Y-pEs9tTYi2N&q=85&s=87af0084542bed09689bfccec6704ef0" alt="Bifrost Identity-Aware Proxy section with Cloudflare Access selected, showing Mode, Team domain, and Application AUD tag fields" width="2914" height="1666" data-path="media/user-provisioning/auth-proxy/bifrost-cloudflare-iap.png" />
    </Frame>
  </Step>

  <Step title="Choose a mode">
    Select **Login only** (authenticate against existing roles) or **Full** (map roles and teams from the token). See [Modes](#modes) above.
  </Step>

  <Step title="Fill in the Cloudflare fields">
    | Field | Value |
    | - | - |
    | **Team domain (issuer)** | Your Cloudflare team domain, e.g. `https://<team>.cloudflareaccess.com`. Bifrost derives the JWKS endpoint and the `Cf-Access-Jwt-Assertion` header automatically. |
    | **Application AUD tag** | The Audience tag from your Access application, binding the token to this application. |

    The **Advanced** section lets you override the request header, supply an explicit JWKS URL, or change the identity claim - all optional for Cloudflare Access.
  </Step>

## Step 3: Enable the Identity-Aware Proxy in Bifrost (cont. 1)

  <Step title="Save">
    Save the provider configuration. Click **Verify & Next** and complete the wizard.

    Identity-Aware Proxy changes on an already-enabled provider - turning IAP on or off, switching the proxy type, or editing the team domain, AUD tag, JWKS, or mode - are hot-reloaded and take effect immediately (and are propagated to peer nodes in a cluster).
  </Step>
</Steps>

***
