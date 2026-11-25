---
title: "Setup SCIM: Step 3: Configure the SCIM App (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Setup SCIM: Step 3: Configure the SCIM App (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-scim.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-scim-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-scim-4.md
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Setup SCIM: Step 3: Configure the SCIM App (cont. 1).

## Step 3: Configure the SCIM App (cont. 1)

> [accordion] Syncing custom profile attributes (e.g. employeeId, costCenter, division)
>
> Custom attributes need to be declared in the SCIM app schema before Okta can include them in provisioning payloads.
>
> Go to Directory → Profile Editor and select the Bifrost SCIM app profile. Click Add Attribute.
>
> Okta Profile Editor for the Bifrost SCIM app showing the Add Attribute and Mappings buttons
>
> Profile Editor for the Bifrost SCIM app - click Add Attribute to declare a new custom field.
>
> Configure the attribute - for example, for Employee ID:
>
> | Field | Value |
> | - | - |
> | Display name | Employee ID |
> | Variable name | employeeID |
> | External name | employeeID |
> | External namespace | urn:ietf:params:scim:schemas:extension:enterprise:2.0:User |
>
> Add Attribute dialog with Display name Employee ID, Variable name employeeID, and External name employeeID filled in
>
> Add Attribute dialog - the External name is what Bifrost receives and must match exactly what you configure in Bifrost's SCIM attribute settings.
>
> Click Save, then click Mappings on the Bifrost SCIM profile.
>
> Bifrost SCIM Attribute Mappings screen with Go to Profile Editor and Force Sync buttons
>
> Click Mappings on the Bifrost SCIM profile to open the attribute mapping view.
>
> Select the Okta User → Bifrost SCIM tab.
>
> Okta User to Bifrost SCIM mapping direction tab showing attribute mapping fields
>
> Okta User to Bifrost SCIM mapping direction - map each Okta profile field to the corresponding SCIM attribute.
>
> Scroll to find your attribute and set its source from the Okta user profile - e.g. user.employeeNumber → employeeID. Click Save Mappings.
>
> Attribute mapping row showing user.employeeID mapped to the employeeID SCIM attribute
>
> Mapping user.employeeID from the Okta user profile to the employeeID SCIM attribute.
>

## Step 3: Configure the SCIM App (cont. 2)

> Back in Bifrost, go to Attribute Mapping in the provider setup and add a SCIM Attribute entry for employeeID. The External name you set in Okta must match this exactly.
>
> Bifrost Attribute Mapping step showing SCIM Attributes section with employeeID custom attribute entry
>
> In Bifrost's Attribute Mapping step, add the custom SCIM attribute using the same External name configured in Okta.
>
> > [!NOTE]
> >
> > The External name in Okta's Profile Editor and the SCIM attribute name in Bifrost must match exactly - including case.
