---
title: "Setup SCIM: Step 3: Configure the SCIM App (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Setup SCIM: Step 3: Configure the SCIM App (cont. 1)."
relates_to: ["bifrost-enterprise-setting-up-okta-scim", "bifrost-enterprise-setting-up-okta-scim-3", "bifrost-enterprise-setting-up-okta-scim-5"]
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Setup SCIM: Step 3: Configure the SCIM App (cont. 1).

## Step 3: Configure the SCIM App (cont. 1)

    <Accordion title="Syncing custom profile attributes (e.g. employeeId, costCenter, division)">
      Custom attributes need to be declared in the SCIM app schema before Okta can include them in provisioning payloads.

      Go to **Directory** → **Profile Editor** and select the **Bifrost SCIM** app profile. Click **Add Attribute**.

      <Frame caption="Profile Editor for the Bifrost SCIM app - click Add Attribute to declare a new custom field.">
        <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-profile-editor-add-attribute.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=07563b437a98fcba02f03830f0a2928c" alt="Okta Profile Editor for the Bifrost SCIM app showing the Add Attribute and Mappings buttons" width="3024" height="1590" data-path="media/user-provisioning/okta/okta-profile-editor-add-attribute.png" />
      </Frame>

      Configure the attribute - for example, for `Employee ID`:

      | Field | Value |
      | - | - |
      | **Display name** | `Employee ID` |
      | **Variable name** | `employeeID` |
      | **External name** | `employeeID` |
      | **External namespace** | `urn:ietf:params:scim:schemas:extension:enterprise:2.0:User` |

      <Frame caption="Add Attribute dialog - the External name is what Bifrost receives and must match exactly what you configure in Bifrost's SCIM attribute settings.">
        <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-custom-attribute-employee-id.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=9848603762ffc09986b1725e3aef1076" alt="Add Attribute dialog with Display name Employee ID, Variable name employeeID, and External name employeeID filled in" width="3024" height="1590" data-path="media/user-provisioning/okta/okta-custom-attribute-employee-id.png" />
      </Frame>

      Click **Save**, then click **Mappings** on the Bifrost SCIM profile.

## Step 3: Configure the SCIM App (cont. 2)

      <Frame caption="Click Mappings on the Bifrost SCIM profile to open the attribute mapping view.">
        <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-scim-custom-attribute-mapping-button.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=54ef15acb1d8da6d9bc4037c7fb043da" alt="Bifrost SCIM Attribute Mappings screen with Go to Profile Editor and Force Sync buttons" width="3024" height="1590" data-path="media/user-provisioning/okta/okta-scim-custom-attribute-mapping-button.png" />
      </Frame>

      Select the **Okta User → Bifrost SCIM** tab.

      <Frame caption="Okta User to Bifrost SCIM mapping direction - map each Okta profile field to the corresponding SCIM attribute.">
        <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-custom-attribute-mapping.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=f843fe38f31233d1016e170f14ff8a42" alt="Okta User to Bifrost SCIM mapping direction tab showing attribute mapping fields" width="3024" height="1590" data-path="media/user-provisioning/okta/okta-custom-attribute-mapping.png" />
      </Frame>

      Scroll to find your attribute and set its source from the Okta user profile - e.g. `user.employeeNumber` → `employeeID`. Click **Save Mappings**.

      <Frame caption="Mapping user.employeeID from the Okta user profile to the employeeID SCIM attribute.">
        <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-custom-attribute-mapping-employeeid.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=3236b8e18bc53a7ddb51decff30bd19b" alt="Attribute mapping row showing user.employeeID mapped to the employeeID SCIM attribute" width="3024" height="1590" data-path="media/user-provisioning/okta/okta-custom-attribute-mapping-employeeid.png" />
      </Frame>
