---
title: "Setup SCIM"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/scim.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Setup SCIM."
relates_to: ["bifrost-enterprise-setting-up-generic-oidc-scim-2"]
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Setup SCIM.

> Enable real-time user and group provisioning from any SCIM 2.0-capable identity provider to Bifrost Enterprise.

Bifrost exposes a SCIM 2.0 endpoint that any compatible identity provider can push user and group changes to in real time - new users are provisioned, deactivated users are suspended, and group memberships are updated without waiting for the next background sync cycle.

<Note>
  Complete [SSO using OIDC](./oidc) before setting up SCIM. SCIM provisioning runs alongside your OIDC integration - it does not replace it.
</Note>

***

## Step 1: Enable SCIM in Bifrost

<Steps>
  <Step title="Open your OIDC provider">
    In your Bifrost dashboard, go to **Governance** → **User Provisioning** and open your configured Generic OIDC provider.

    <Frame caption="The provider dashboard showing your connection details, attribute mappings, and quick actions.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/generic-oidc/bifrost-provider-dashboard.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=c4b4ec085db196363d237f07e60dd13e" alt="Bifrost Generic OIDC provider dashboard showing connection details, attribute mappings, and quick action buttons" width="2912" height="1664" data-path="media/user-provisioning/generic-oidc/bifrost-provider-dashboard.png" />
    </Frame>
  </Step>

  <Step title="Enable SCIM provisioning">
    Click the settings icon to open **Provider Configuration**.

    Toggle on **Enable SCIM Provisioning** and click **Verify & Next**.

    <Frame caption="Enable SCIM Provisioning - the SCIM endpoint URL and bearer token are generated after saving.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/generic-oidc/bifrost-enable-scim.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=d3fc3fef25884645976f498dd2069b90" alt="Bifrost Provider Configuration with Enable SCIM Provisioning toggle turned on" width="2912" height="1664" data-path="media/user-provisioning/generic-oidc/bifrost-enable-scim.png" />
    </Frame>
  </Step>

  <Step title="Copy the SCIM credentials">
    After saving, Bifrost shows a **Setup Complete** dialog with:

    * **SCIM Endpoint URL** - the base URL your IdP will send provisioning requests to (e.g. `https://<your-bifrost-domain>/scim/v2`)
    * **Provisioning Token** - the bearer token your IdP uses to authenticate requests

## Step 1: Enable SCIM in Bifrost (cont. 1)

    <Frame caption="Setup Complete - copy the SCIM Endpoint URL and Provisioning Token before closing this dialog.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/generic-oidc/bifrost-scim-token-dialog.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=11dab49090146d5132d0874a425eaa1e" alt="Bifrost Setup Complete dialog displaying the SCIM Endpoint URL and one-time Provisioning Token" width="2912" height="1664" data-path="media/user-provisioning/generic-oidc/bifrost-scim-token-dialog.png" />
    </Frame>

    <Warning>
      The provisioning token is only shown once. Store it somewhere safe before closing. You can rotate it later, but the previous token becomes invalid immediately.
    </Warning>
  </Step>
</Steps>

***
