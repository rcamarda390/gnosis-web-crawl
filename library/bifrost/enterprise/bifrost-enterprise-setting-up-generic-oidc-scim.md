---
title: "Setup SCIM"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/scim.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Setup SCIM."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-generic-oidc-scim-2.md
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Setup SCIM.

> Enable real-time user and group provisioning from any SCIM 2.0-capable identity provider to Bifrost Enterprise.

Bifrost exposes a SCIM 2.0 endpoint that any compatible identity provider can push user and group changes to in real time - new users are provisioned, deactivated users are suspended, and group memberships are updated without waiting for the next background sync cycle.

> [!NOTE]
>
> Complete [SSO using OIDC](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-generic-oidc-oidc.md) before setting up SCIM. SCIM provisioning runs alongside your OIDC integration - it does not replace it.

## Step 1: Enable SCIM in Bifrost

1. Open your OIDC provider

In your Bifrost dashboard, go to Governance → User Provisioning and open your configured Generic OIDC provider.

Bifrost Generic OIDC provider dashboard showing connection details, attribute mappings, and quick action buttons

The provider dashboard showing your connection details, attribute mappings, and quick actions.

2. Enable SCIM provisioning

Click the settings icon to open Provider Configuration.

Toggle on Enable SCIM Provisioning and click Verify & Next.

Bifrost Provider Configuration with Enable SCIM Provisioning toggle turned on

Enable SCIM Provisioning - the SCIM endpoint URL and bearer token are generated after saving.

3. Copy the SCIM credentials

After saving, Bifrost shows a Setup Complete dialog with:

* SCIM Endpoint URL - the base URL your IdP will send provisioning requests to (e.g. https://<your-bifrost-domain>/scim/v2)
* Provisioning Token - the bearer token your IdP uses to authenticate requests

Bifrost Setup Complete dialog displaying the SCIM Endpoint URL and one-time Provisioning Token

Setup Complete - copy the SCIM Endpoint URL and Provisioning Token before closing this dialog.

> [!WARNING]
>
> The provisioning token is only shown once. Store it somewhere safe before closing. You can rotate it later, but the previous token becomes invalid immediately.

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
    provider: "generic"
    config:
      issuerUrl: "https://idp.company.com"
      clientId: "..."
      clientSecret: "env.OIDC_CLIENT_SECRET"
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

Then use this token as the Bearer Token and your deployment's SCIM endpoint as the SCIM Base URL in Step 2 below.
