---
title: "SSO using OIDC: Step 2: Enable role claims on the project (optional)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-zitadel/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 2: Enable role claims on the project (optional)."
relates_to: ["bifrost-enterprise-setting-up-zitadel-oidc", "bifrost-enterprise-setting-up-zitadel-oidc-3"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-zitadel/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 2: Enable role claims on the project (optional).

## Step 2: Enable role claims on the project (optional)

<Note>
  Skip this step if you plan to map roles using a different claim (e.g. groups or a custom attribute) rather than Zitadel project roles.
</Note>

<Steps>
  <Step title="Enable Return user roles during authentication">
    Open **Projects → your project → General** and enable:

    * **Return user roles during authentication** - required for role claims to appear in the token
    * **Only authorized users can authenticate** - enforces that every user has at least one project role

    <Frame caption="Project General settings - enable Return user roles during authentication to include role claims in the token.">
      <img src="https://mintcdn.com/bifrost/ygSbDQM0m0mDvLnA/media/user-provisioning/zitadel/zitadel-return-user-roles.png?fit=max&auto=format&n=ygSbDQM0m0mDvLnA&q=85&s=77c1274275a12a2294c99ca6fe99a6fc" alt="Zitadel project General settings showing Return user roles during authentication checkbox enabled" width="2212" height="1668" data-path="media/user-provisioning/zitadel/zitadel-return-user-roles.png" />
    </Frame>

    Note the **Project ID** - you will need it for the Bifrost configuration.

    <Note>
      Without **Return user roles during authentication**, the token will not contain role claims and every user will fall back to the default role.
    </Note>
  </Step>
</Steps>

***

## Step 3: Create project roles (optional)

<Steps>
  <Step title="Add roles to the project">
    In the same project, open the **Roles** tab and create a role for each Bifrost role you plan to map (e.g. `Bifrost-Admin`, `Bifrost-Viewer`).

    <Frame caption="Project Roles - create roles that match the values you will use in Bifrost attribute mappings.">
      <img src="https://mintcdn.com/bifrost/ygSbDQM0m0mDvLnA/media/user-provisioning/zitadel/zitadel-project-roles.png?fit=max&auto=format&n=ygSbDQM0m0mDvLnA&q=85&s=cf07b61204406ffea835124f13a315cf" alt="Zitadel project Roles tab showing Bifrost-Admin and Bifrost-Viewer roles created" width="2212" height="1668" data-path="media/user-provisioning/zitadel/zitadel-project-roles.png" />
    </Frame>
  </Step>

  <Step title="Assign roles to users">
    Go to **Role Assignments** and authorize each user to the relevant project roles.

    <Frame caption="Role Assignments - each user needs at least one project role authorization for the role claim to appear in their token.">
      <img src="https://mintcdn.com/bifrost/ygSbDQM0m0mDvLnA/media/user-provisioning/zitadel/zitadel-role-assignments.png?fit=max&auto=format&n=ygSbDQM0m0mDvLnA&q=85&s=0b8266d44994b09983c479edba07f4d0" alt="Zitadel Role Assignments screen showing users assigned to Bifrost-Admin and Bifrost-Viewer roles" width="2212" height="1668" data-path="media/user-provisioning/zitadel/zitadel-role-assignments.png" />
    </Frame>
  </Step>
</Steps>

***

## Step 4: Configure token settings

<Steps>
  <Step title="Set auth token type and enable claims">
    In the application settings, go to **Token Settings**:

    1. Set **Auth Token Type** to **JWT**
    2. Enable **Add user roles to the access token**
    3. Enable **User Info inside ID Token**

    <Frame caption="Token settings - set JWT token type and enable roles and profile info in the ID token.">
      <img src="https://mintcdn.com/bifrost/ygSbDQM0m0mDvLnA/media/user-provisioning/zitadel/zitadel-token-settings.png?fit=max&auto=format&n=ygSbDQM0m0mDvLnA&q=85&s=0d0ea5cc950db6320903db38531bd0d7" alt="Zitadel application token settings showing JWT type selected and Add user roles to access token enabled" width="2212" height="1668" data-path="media/user-provisioning/zitadel/zitadel-token-settings.png" />
    </Frame>
  </Step>
</Steps>

***
