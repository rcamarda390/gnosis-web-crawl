---
title: "Setup SCIM: Alternative: seed the token declaratively (Helm / config.json)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Setup SCIM: Alternative: seed the token declaratively (Helm / config.json)."
relates_to: ["bifrost-enterprise-setting-up-okta-scim", "bifrost-enterprise-setting-up-okta-scim-3"]
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Setup SCIM: Alternative: seed the token declaratively (Helm / config.json).

## Alternative: seed the token declaratively (Helm / config.json)

If you manage Bifrost with Helm or a static `config.json` (GitOps), you can seed the **Provisioning Token** yourself instead of generating it in the dashboard.

<Steps>
  <Step title="Generate a token">
    ```bash theme={null}
    openssl rand -base64 32 | tr '+/' '-_' | tr -d '='
    ```

    This produces a URL-safe token in the same format Bifrost mints internally.
  </Step>

  <Step title="Add it to your SCIM config">
    Helm `values.yaml`:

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

    The same keys (`provisioningToken`, `claimScimAttributes`, `claimsSyncMode`) apply directly under `scim_config.config` in a raw `config.json`.
  </Step>
</Steps>

<Warning>
  Keep the token in a Kubernetes Secret and reference it with the `env.` prefix - never commit the literal value. Rotating the token in the dashboard invalidates any value seeded here.
</Warning>

Then use this token as the **API Token** and your deployment's SCIM endpoint as the **SCIM 2.0 Base URL** in [Step 3](#step-3-configure-the-scim-app) - the rest of the Okta setup is identical.

***

## Provisioning source

The provider configuration includes a **Provisioning source** setting that controls whether IdP login claims still provision users, or whether SCIM is the sole source of truth:

<Frame caption="The Provisioning source setting in the provider configuration - choose between SCIM and login claims (default) or SCIM only.">
  <img src="https://mintcdn.com/bifrost/BA383rIWIhMH5bnQ/media/user-provisioning/scim-provisioning-source.png?fit=max&auto=format&n=BA383rIWIhMH5bnQ&q=85&s=10a69800e0241a2e9c642c36051c5155" alt="Provisioning source dropdown showing SCIM and login claims (default) and SCIM only - ignore login claims options" width="1692" height="470" data-path="media/user-provisioning/scim-provisioning-source.png" />
</Frame>

| Option | Config value | Behavior |
| - | - | - |
| **SCIM and login claims** (default) | `both` | Both SCIM and IdP login / token-refresh claims create and update users, roles, teams, and business units. |
| **SCIM only - ignore login claims** | `scim` | SCIM is the sole source of truth. OIDC claims will be ignored and will never create or update users from claims - new users must be pushed by SCIM. Users not already provisioned by SCIM are denied access at login. |

Choose **SCIM only** when provisioning must be fully controlled by your IdP's SCIM app and login-time claim changes should never alter membership. Leave it on the default **SCIM and login claims** if users are also provisioned just-in-time on first login.

This maps to the `claimsSyncMode` config key (`both` or `scim`) and is inert when SCIM is disabled - claims always sync then.

***
