---
title: "Setup SCIM: Step 4: Assign Users and Push Groups (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Setup SCIM: Step 4: Assign Users and Push Groups (cont. 1)."
relates_to: ["bifrost-enterprise-setting-up-okta-scim", "bifrost-enterprise-setting-up-okta-scim-5"]
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-okta/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Setup SCIM: Step 4: Assign Users and Push Groups (cont. 1).

## Step 4: Assign Users and Push Groups (cont. 1)

    <Frame caption="Push by rule - set a filter (e.g. Group name starts with 'Bifrost') to automatically push all matching groups.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-scim-push-groups-by-rule.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=886b3c94b7a11f92ad8c2af9a3782bab" alt="Push Groups by rule dialog with Rule name Bifrost Groups and Group name filter starting with Bifrost" width="2128" height="1480" data-path="media/user-provisioning/okta/okta-scim-push-groups-by-rule.png" />
    </Frame>

    Once groups are pushed and showing as **Active**, Bifrost tracks their membership in real time.

    <Frame caption="Pushed groups showing as Active - Bifrost now tracks membership changes for these groups in real time.">
      <img src="https://mintcdn.com/bifrost/xzA5tsApkV1N-gkH/media/user-provisioning/okta/okta-scim-push-groups-active.png?fit=max&auto=format&n=xzA5tsApkV1N-gkH&q=85&s=c32d1d0793120b59deab230dcdadfd83" alt="Push Groups list showing Bifrost-Admin and Bifrost-Viewer groups with Active push status" width="2128" height="1480" data-path="media/user-provisioning/okta/okta-scim-push-groups-active.png" />
    </Frame>

    In Bifrost, configure **Attribute-to-Team** or **Attribute-to-Business Unit** mappings using the group `displayName` as the match value to automatically assign users to teams or business units based on their group membership.
  </Step>
</Steps>

***

## Step 5: Verify in Bifrost

Once assignments and group pushes are active, confirm everything is syncing correctly.

* Go to **Governance** → **Users** to see provisioned users and their assigned roles
* Go to **Governance** → **Teams** to see teams populated from pushed groups
* Go to **Governance** → **Business Units** to see business units resolved from group or attribute mappings

Changes in Okta - new assignments, group membership updates, deactivations - will reflect in Bifrost in real time.

***

## How Sync Works

**Real-time push** - Okta pushes user and group changes to Bifrost immediately when they occur.

**Background reconciliation** - if you configured an API token in [SSO using OIDC Step 4](./oidc#step-4-copy-your-credentials), Bifrost also runs a full reconciliation every 24 hours to catch anything the SCIM push may have missed.

***

## Troubleshooting

**Test API Credentials fails** - verify the SCIM Base URL has no trailing slash and the API token matches exactly what Bifrost generated. Rotate the token in Bifrost and update Okta if needed.

**Users are pushed but have no role** - SCIM provisions the user record; role assignment comes from attribute mappings in the OIDC provider. Confirm your Attribute-to-Role mappings are set and the relevant claims are present in the JWT.

**Custom attribute is not arriving in Bifrost** - confirm the External name in Okta's Profile Editor matches the SCIM attribute name in Bifrost exactly (case-sensitive). Also verify the Okta User → Bifrost SCIM mapping direction is saved.

**Group membership is not syncing** - ensure groups are added under **Push Groups**, not just **Assignments**. Assignments sync users; Push Groups syncs group membership.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
