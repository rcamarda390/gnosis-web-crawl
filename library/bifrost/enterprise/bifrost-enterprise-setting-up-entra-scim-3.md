---
title: "Setup SCIM: Step 2: Configure Entra provisioning (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-entra/scim.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Setup SCIM: Step 2: Configure Entra provisioning (cont. 1)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-scim.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-scim-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-scim-4.md
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-entra/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Setup SCIM: Step 2: Configure Entra provisioning (cont. 1).

## Step 2: Configure Entra provisioning (cont. 1)

> [accordion] Syncing custom profile attributes (e.g. employeeId, department, costCenter)
>
> To include a custom attribute in the SCIM payload Entra sends to Bifrost:
>
> 1. Open Attribute mapping and stay on the Users tab
> 2. Click Add attribute mapping
> 3. Set the Source attribute to the Entra user property (e.g. employeeId, department)
> 4. Set the Target attribute to the corresponding SCIM attribute name (e.g. urn:ietf:params:scim:schemas:extension:enterprise:2.0:User:employeeNumber)
> 5. Click Add, then Save
>
> Entra attribute mapping panel mapping employeeId to the SCIM enterprise employeeNumber attribute
>
> Attribute mapping - map an Entra user attribute to the SCIM attribute Bifrost will receive.
>
> Back in Bifrost, go to Attribute Mapping in the provider setup and add a SCIM Attribute entry using the same attribute name. The name must match exactly - including case.

4. Enable provisioning

Open Manage → Provisioning, confirm Provisioning Mode is Automatic, set Provisioning Status to On and click Save.

Entra Provisioning settings page with Provisioning Status toggle set to On

Set Provisioning Status to On to start the SCIM sync cycle.

## Step 3: Assign users and groups

1. Assign users or groups to the application

Go to Enterprise applications → Bifrost Enterprise → Users and groups.

Click Add user/group and select the users or groups you want to provision into Bifrost.

Entra Enterprise Application Users and groups page with Add user/group button highlighted

Users and groups - only users and groups assigned here are included in the SCIM provisioning scope.

> [!NOTE]
>
> Only users and groups explicitly assigned to the application are provisioned when the provisioning scope is set to Sync only assigned users and groups (the default). Set scope to Sync all users and groups only if you want to provision your entire directory.

Assigned users are pushed to Bifrost during the next provisioning cycle (typically within 40 minutes). When a user is unassigned or disabled in Entra, Bifrost deactivates them in real time.

2. Trigger an on-demand sync (optional)

To provision a specific user immediately without waiting for the next cycle, go to the Provisioning tab and click Provision on demand.

Search for the user, select them, and click Provision.

Entra Provision on demand screen with a user selected and Provision button

Provision on demand - push a specific user to Bifrost immediately for testing or urgent onboarding.

## Step 4: Verify in Bifrost

Once provisioning is active, confirm everything is syncing correctly.

* Go to Governance → Users to see provisioned users and their assigned roles
* Go to Governance → Teams to see teams populated from synced groups
* Go to Governance → Business Units to see business units resolved from group or attribute mappings

Changes in Entra - new assignments, group membership updates, deactivations - will reflect in Bifrost within the provisioning cycle (typically 40 minutes for incremental cycles, up to 4 hours for the initial cycle).

## How sync works

Initial cycle - on first enable, Entra performs a full sync of all in-scope users and groups. This can take up to 4 hours for large directories.

Incremental cycles - after the initial sync, Entra pushes only changes (new users, deactivations, attribute updates, group membership changes) every \~40 minutes.

No background reconciliation while SCIM Provisioning is on - Bifrost's scheduled directory sync from the Microsoft Graph API is turned off while SCIM Provisioning is enabled, so make sure Entra's provisioning job pushes every change, including deactivations.
