---
title: "Setup SCIM"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Setup SCIM."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-scim-2.md
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Setup SCIM.

> Enable real-time user and group provisioning from Okta to Bifrost Enterprise using SCIM 2.0.

SCIM (System for Cross-domain Identity Management) keeps Bifrost in sync with Okta in real time - new users are provisioned, deactivated users are suspended, and group memberships are updated without waiting for the next login or background sync.

> [!NOTE]
>
> Complete [SSO using OIDC](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-oidc.md) before setting up SCIM. Okta does not support SCIM on a custom OIDC app, so SCIM runs as a separate app alongside your existing OIDC integration.

## Step 1: Enable SCIM in Bifrost

1. Open your Okta provider

In your Bifrost dashboard, go to Governance → User Provisioning and open your configured Okta provider.

Bifrost Okta provider dashboard showing connection details and attribute mappings

The Okta provider dashboard showing your connection details and attribute mappings.

2. Enable SCIM provisioning

Click the settings icon to open Provider Configuration.

Toggle on Enable SCIM Provisioning and click Save & Enable.

Bifrost Provider Configuration with Enable SCIM Provisioning toggle turned on

Enable SCIM Provisioning in Provider Configuration - the SCIM endpoint URL and token are generated after saving.

3. Copy the SCIM credentials

After saving, Bifrost shows a Setup Complete dialog with:

* SCIM Endpoint URL - the base URL Okta will send provisioning requests to
* Provisioning Token - the bearer token Okta uses to authenticate

Copy both values now - you will need them in Step 3.

Bifrost Setup Complete dialog displaying the SCIM Endpoint URL and one-time Provisioning Token

Setup Complete dialog showing the SCIM Endpoint URL and Provisioning Token.

> [!WARNING]
>
> The provisioning token is only shown once. Store it somewhere safe before closing this dialog. You can always rotate it later, but the previous token will immediately become invalid.

## Alternative: seed the token declaratively (Helm / config.json)

If you manage Bifrost with Helm or a static config.json (GitOps), you can seed the Provisioning Token yourself instead of generating it in the dashboard.

1. Generate a token

```bash theme={null}
openssl rand -base64 32 | tr '+/' '-_' | tr -d '='
```

This produces a URL-safe token in the same format Bifrost mints internally.

2. Add it to your SCIM config

Helm values.yaml:

```yaml theme={null}
bifrost:
  scim:
    enabled: true
    provider: "okta"
    config:
      issuerUrl: "https://your-domain.okta.com/oauth2/default"
      clientId: "..."
      clientSecret: "env.OKTA_CLIENT_SECRET"
      apiToken: "env.OKTA_API_TOKEN"
      provisioningToken: "env.SCIM_PROVISIONING_TOKEN"   # or the literal token
      claimScimAttributes:                                # per-claim SCIM interpretation
        groups:
          attributeType: "group"        # "user" (SCIM User attribute) or "group" (match SCIM Group)
          attributeValue: "displayName"
      claimsSyncMode: "both"                                # provisioning source: "both" (SCIM + login claims) or "scim" (SCIM only - ignore login claims)
```

The same keys (provisioningToken, claimScimAttributes, claimsSyncMode) apply directly under scim_config.config in a raw config.json.

> [!WARNING]
>
> Keep the token in a Kubernetes Secret and reference it with the env. prefix - never commit the literal value. Rotating the token in the dashboard invalidates any value seeded here.

Then use this token as the API Token and your deployment's SCIM endpoint as the SCIM 2.0 Base URL in Step 3 - the rest of the Okta setup is identical.
