---
title: "SSO using OIDC: Step 5: Create a service account for bulk sync (optional)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-zitadel/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 5: Create a service account for bulk sync (optional)."
relates_to: ["bifrost-enterprise-setting-up-zitadel-oidc", "bifrost-enterprise-setting-up-zitadel-oidc-2", "bifrost-enterprise-setting-up-zitadel-oidc-4"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-zitadel/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 5: Create a service account for bulk sync (optional).

## Step 5: Create a service account for bulk sync (optional)

<Note>
  This step is only required if you want Bifrost to import users in bulk and sync them in the background every 24 hours. If you only need SSO login, skip this step.
</Note>

<Steps>
  <Step title="Create the service account">
    Navigate to **Users → Service Accounts → New**.

    Name it (e.g. `Bifrost Service Account`) and create it.
  </Step>

  <Step title="Generate a client secret">
    Open the service account and go to **Actions → Generate Client Secret**.

    <Frame caption="Generate a client secret for the service account - copy both the Client ID and Client Secret immediately.">
      <img src="https://mintcdn.com/bifrost/ygSbDQM0m0mDvLnA/media/user-provisioning/zitadel/zitadel-service-account-key.png?fit=max&auto=format&n=ygSbDQM0m0mDvLnA&q=85&s=50451dcbafd67d671f6347041f31dadf" alt="Zitadel Bifrost Service Account page with Actions menu open showing Generate Client Secret option" width="2212" height="1668" data-path="media/user-provisioning/zitadel/zitadel-service-account-key.png" />
    </Frame>

    Copy the **Client ID** and **Client Secret** immediately - the secret is shown only once.

    <Warning>
      Store the service account Client Secret in your password manager. It cannot be retrieved after this screen.
    </Warning>
  </Step>

  <Step title="Grant the service account org access">
    Go to **Organization → Managers → Add Manager**, select the service account, and assign it the **Org User Manager** role (or **Org Owner Viewer** for broader visibility).

## Step 5: Create a service account for bulk sync (optional) (cont. 1)

    <Frame caption="Organization Managers - add the service account as an admin so Bifrost can list users for directory sync.">
      <img src="https://mintcdn.com/bifrost/ygSbDQM0m0mDvLnA/media/user-provisioning/zitadel/zitadel-service-account-role.png?fit=max&auto=format&n=ygSbDQM0m0mDvLnA&q=85&s=5d7f02f3e1865f6f6181b88bd7a299e4" alt="Zitadel Add an Administrator dialog showing Bifrost Service Account being added with org manager role" width="2212" height="1668" data-path="media/user-provisioning/zitadel/zitadel-service-account-role.png" />
    </Frame>
  </Step>
</Steps>

***
