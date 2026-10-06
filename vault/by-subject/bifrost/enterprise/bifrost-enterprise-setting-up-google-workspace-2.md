---
title: "SSO using OIDC: Step 3: Create a service account for Directory API access (optional)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-google-workspace.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 3: Create a service account for Directory API access (optional)."
relates_to: ["bifrost-enterprise-setting-up-google-workspace", "bifrost-enterprise-setting-up-google-workspace-3"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-google-workspace.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 3: Create a service account for Directory API access (optional).

## Step 3: Create a service account for Directory API access (optional)

<Note>
  Skip this section if you only need SSO login and do not want directory-based user import or team sync.
</Note>

<Steps>
  <Step title="Create the service account">
    Go to **IAM & Admin → Service Accounts** and click **Create service account**.

    <Frame caption="Create a service account - the account is used to call the Admin Directory API on behalf of Bifrost.">
      <img src="https://mintcdn.com/bifrost/x9m_tjojcicOh-gd/media/user-provisioning/gws-service-account-id.png?fit=max&auto=format&n=x9m_tjojcicOh-gd&q=85&s=67ab550bdaac15649c0a86f525c6c911" alt="Google Cloud Console Service Accounts page with Create service account button" width="3488" height="2090" data-path="media/user-provisioning/gws-service-account-id.png" />
    </Frame>

    Give it a name (e.g. `bifrost-provisioning`). Skip the **Grant this service account access to project** step - no GCP IAM roles are required; access is granted via domain-wide delegation in Step 4.
  </Step>

  <Step title="Generate a JSON key">
    Open the service account, go to **Keys → Add Key → Create new key**, and select **JSON**.

    <Frame caption="Create a new JSON key - download and store the file securely. This is the only time you can download it.">
      <img src="https://mintcdn.com/bifrost/x9m_tjojcicOh-gd/media/user-provisioning/gws-service-key-creation.png?fit=max&auto=format&n=x9m_tjojcicOh-gd&q=85&s=01d692119665ed429fa2b358ff89b193" alt="Service account Keys tab with Add Key dropdown and Create new key option selected" width="5418" height="2492" data-path="media/user-provisioning/gws-service-key-creation.png" />
    </Frame>

    Download and store the JSON key file securely.
  </Step>

  <Step title="Copy the Unique ID">
    From the service account **Details** tab, copy the **Unique ID** - a numeric value, **not** the email or the OAuth Client ID.
  </Step>
</Steps>

***

## Step 4: Enable the Admin SDK and set up domain-wide delegation (optional)

<Note>
  Required only if you created a service account in Step 3.
</Note>

<Steps>
  <Step title="Enable the Admin SDK API">
    Go to **APIs & Services → Library**, search for **Admin SDK API**, and click **Enable**.
  </Step>

  <Step title="Configure domain-wide delegation">
    In the [Google Admin Console](https://admin.google.com), go to **Security → Access and data control → API controls → Manage Domain Wide Delegation**.

    <Frame caption="Domain-wide delegation - authorize the service account to call the Directory API on behalf of an admin user.">
      <img src="https://mintcdn.com/bifrost/x9m_tjojcicOh-gd/media/user-provisioning/gws-domain-wide-delegation.png?fit=max&auto=format&n=x9m_tjojcicOh-gd&q=85&s=abc276808b1a43d20769ee0fa8a30431" alt="Google Admin Console Domain-Wide Delegation page with Add new entry button" width="3868" height="2314" data-path="media/user-provisioning/gws-domain-wide-delegation.png" />
    </Frame>

    Click **Add new** and enter:

    * **Client ID**: the service account Unique ID from Step 3
    * **OAuth scopes** (copy all three, comma-separated):

    ```
    https://www.googleapis.com/auth/admin.directory.user.readonly,
    https://www.googleapis.com/auth/admin.directory.group.readonly,
    https://www.googleapis.com/auth/admin.directory.group.member.readonly
    ```

    Click **Authorize**.

    <Note>
      Domain-wide delegation requires impersonating an admin user. Choose an admin email that will persist (e.g. a dedicated `sso-admin@company.com`) - Bifrost uses this as the **Admin Email** in Step 5.
    </Note>
  </Step>
</Steps>

***
