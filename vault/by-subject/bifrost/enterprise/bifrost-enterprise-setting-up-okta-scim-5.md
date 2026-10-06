---
title: "Setup SCIM: Step 3: Configure the SCIM App (cont. 3)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Setup SCIM: Step 3: Configure the SCIM App (cont. 3)."
relates_to: ["bifrost-enterprise-setting-up-okta-scim", "bifrost-enterprise-setting-up-okta-scim-4", "bifrost-enterprise-setting-up-okta-scim-6"]
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Setup SCIM: Step 3: Configure the SCIM App (cont. 3).

## Step 3: Configure the SCIM App (cont. 3)

      Back in Bifrost, go to **Attribute Mapping** in the provider setup and add a **SCIM Attribute** entry for `employeeID`. The External name you set in Okta must match this exactly.

      <Frame caption="In Bifrost's Attribute Mapping step, add the custom SCIM attribute using the same External name configured in Okta.">
        <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/bifrost-custom-user-attribute-scim.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=074018da69e5ed39f0c52f0d6be06d6e" alt="Bifrost Attribute Mapping step showing SCIM Attributes section with employeeID custom attribute entry" width="2914" height="1670" data-path="media/user-provisioning/okta/bifrost-custom-user-attribute-scim.png" />
      </Frame>

      <Note>
        The **External name** in Okta's Profile Editor and the SCIM attribute name in Bifrost must match exactly - including case.
      </Note>
    </Accordion>
  </Step>
</Steps>

***

## Step 4: Assign Users and Push Groups

<Steps>
  <Step title="Assign users">
    Go to the **Assignments** tab in the Bifrost SCIM app.

    Click **Assign** → **Assign to People** or **Assign to Groups** and select the users or groups to sync with Bifrost.

    <Frame caption="Assign users or groups from the Assignments tab - users are pushed to Bifrost immediately on assignment.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-scim-assignments.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=bf9b1117d92b45b0f576fd43fbd1f563" alt="Bifrost SCIM app Assignments tab with Assign dropdown showing Assign to People and Assign to Groups options" width="2128" height="1480" data-path="media/user-provisioning/okta/okta-scim-assignments.png" />
    </Frame>

    Assigned users are pushed to Bifrost immediately. When a user is unassigned or deactivated in Okta, Bifrost deactivates them in real time.
  </Step>

  <Step title="Push groups (for team and BU mapping)">
    If you use group membership to drive Bifrost team or business unit assignments, you need to push the groups themselves - not just the users in them.

    Go to the **Push Groups** tab in the Bifrost SCIM app and click **Push Groups**.

    You can push groups **by name** (search for specific groups) or **by rule** (create a filter that automatically pushes any matching groups - useful if your groups follow a naming convention like `Bifrost-*`).

    <Frame caption="Push Groups tab - choose to find groups by name or create a rule to push all matching groups automatically.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-scim-push-groups.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=54b53f7cc922d1cf43f0fb5c89e6f6a7" alt="Push Groups tab showing Find groups by name and Find groups by rule options" width="3024" height="1592" data-path="media/user-provisioning/okta/okta-scim-push-groups.png" />
    </Frame>
