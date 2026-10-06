---
title: "SSO using OIDC: Step 7: Enable assignment requirement"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 7: Enable assignment requirement."
relates_to: ["bifrost-enterprise-setting-up-entra-oidc", "bifrost-enterprise-setting-up-entra-oidc-3", "bifrost-enterprise-setting-up-entra-oidc-5"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 7: Enable assignment requirement.

## Step 7: Enable assignment requirement

<Steps>
  <Step title="Open the Enterprise Application">
    From the Entra ID main menu, go to **Enterprise applications** and find **Bifrost SSO**.

    <Frame caption="Enterprise Applications list - select Bifrost SSO to open the enterprise application settings.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/entra/entra-oidc-enterprise-apps-list.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=71c86af2539c275d4d4ded518a9a412c" alt="Enterprise Applications list in Microsoft Entra showing the Bifrost SSO entry" width="2912" height="1664" data-path="media/user-provisioning/entra/entra-oidc-enterprise-apps-list.png" />
    </Frame>
  </Step>

  <Step title="Set assignment requirement">
    Go to **Properties**.

    <Frame caption="Enterprise Application Properties - set Assignment required to Yes so only assigned users can sign in.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/entra/entra-oidc-enable-assignment.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=292a193de1e68788774ec3571f0ef3bf" alt="Enterprise Application Properties showing Assignment required and Enabled for users to sign-in toggles" width="2912" height="1664" data-path="media/user-provisioning/entra/entra-oidc-enable-assignment.png" />
    </Frame>

    Set **Assignment required?** to **Yes**, **Enabled for users to sign-in?** to **Yes**, and click **Save**.
  </Step>
</Steps>

***

## Step 8: Assign users and roles

<Steps>
  <Step title="Assign users or groups to the application">
    Go to **Bifrost SSO → Users and groups** and click **Add user/group**.

    Select users or groups, choose the appropriate role (Admin, Developer, or Viewer), and click **Assign**.

    <Frame caption="Users and groups - assign each user or group with a role. A missing role causes the roles claim to be omitted from the token.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/entra/entra-oidc-user-assignments.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=0072855ff045d12a71626194b60db26d" alt="Enterprise Application Users and groups page showing assigned users with their roles" width="2912" height="1664" data-path="media/user-provisioning/entra/entra-oidc-user-assignments.png" />
    </Frame>

    <Tip>
      Assign roles to groups for easier management. All users in a group inherit the assigned role. The group itself must appear in Users and groups with a role selected - adding users to an unassigned group does not propagate roles.
    </Tip>
  </Step>
</Steps>

***
