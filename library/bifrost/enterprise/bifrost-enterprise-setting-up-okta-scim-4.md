---
title: "Setup SCIM: Step 4: Assign Users and Push Groups"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Setup SCIM: Step 4: Assign Users and Push Groups."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-scim.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-scim-3.md
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Setup SCIM: Step 4: Assign Users and Push Groups.

## Step 4: Assign Users and Push Groups

1. Assign users

Go to the Assignments tab in the Bifrost SCIM app.

Click Assign → Assign to People or Assign to Groups and select the users or groups to sync with Bifrost.

Bifrost SCIM app Assignments tab with Assign dropdown showing Assign to People and Assign to Groups options

Assign users or groups from the Assignments tab - users are pushed to Bifrost immediately on assignment.

Assigned users are pushed to Bifrost immediately. When a user is unassigned or deactivated in Okta, Bifrost deactivates them in real time.

2. Push groups (for team and BU mapping)

If you use group membership to drive Bifrost team or business unit assignments, you need to push the groups themselves - not just the users in them.

Go to the Push Groups tab in the Bifrost SCIM app and click Push Groups.

You can push groups by name (search for specific groups) or by rule (create a filter that automatically pushes any matching groups - useful if your groups follow a naming convention like Bifrost-*).

Push Groups tab showing Find groups by name and Find groups by rule options

Push Groups tab - choose to find groups by name or create a rule to push all matching groups automatically.

Push Groups by rule dialog with Rule name Bifrost Groups and Group name filter starting with Bifrost

Push by rule - set a filter (e.g. Group name starts with 'Bifrost') to automatically push all matching groups.

Once groups are pushed and showing as Active, Bifrost tracks their membership in real time.

Push Groups list showing Bifrost-Admin and Bifrost-Viewer groups with Active push status

Pushed groups showing as Active - Bifrost now tracks membership changes for these groups in real time.

In Bifrost, configure Attribute-to-Team or Attribute-to-Business Unit mappings using the group displayName as the match value to automatically assign users to teams or business units based on their group membership.

## Step 5: Verify in Bifrost

Once assignments and group pushes are active, confirm everything is syncing correctly.

* Go to Governance → Users to see provisioned users and their assigned roles
* Go to Governance → Teams to see teams populated from pushed groups
* Go to Governance → Business Units to see business units resolved from group or attribute mappings

Changes in Okta - new assignments, group membership updates, deactivations - will reflect in Bifrost in real time.

## How Sync Works

Real-time push - Okta pushes user and group changes to Bifrost immediately when they occur.

No background reconciliation while SCIM Provisioning is on - even if you configured an API token in [SSO using OIDC Step 4](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta-oidc.md), Bifrost's scheduled directory sync is turned off while SCIM Provisioning is enabled. Make sure Okta pushes every change, including deactivations.

## Troubleshooting

Test API Credentials fails - verify the SCIM Base URL has no trailing slash and the API token matches exactly what Bifrost generated. Rotate the token in Bifrost and update Okta if needed.

Users are pushed but have no role - SCIM provisions the user record; role assignment comes from attribute mappings in the OIDC provider. Confirm your Attribute-to-Role mappings are set and the relevant claims are present in the JWT.

Custom attribute is not arriving in Bifrost - confirm the External name in Okta's Profile Editor matches the SCIM attribute name in Bifrost exactly (case-sensitive). Also verify the Okta User → Bifrost SCIM mapping direction is saved.

Group membership is not syncing - ensure groups are added under Push Groups, not just Assignments. Assignments sync users; Push Groups syncs group membership.
