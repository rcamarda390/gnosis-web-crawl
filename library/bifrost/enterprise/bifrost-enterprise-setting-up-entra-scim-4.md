---
title: "Setup SCIM: How sync works"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-entra/scim.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Setup SCIM: How sync works."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-scim.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-scim-3.md
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-entra/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Setup SCIM: How sync works.

## How sync works

Initial cycle - on first enable, Entra performs a full sync of all in-scope users and groups. This can take up to 4 hours for large directories.

Incremental cycles - after the initial sync, Entra pushes only changes (new users, deactivations, attribute updates, group membership changes) every \~40 minutes.

No background reconciliation while SCIM Provisioning is on - Bifrost's scheduled directory sync from the Microsoft Graph API is turned off while SCIM Provisioning is enabled, so make sure Entra's provisioning job pushes every change, including deactivations.

## Troubleshooting

Test Connection fails - verify the Tenant URL has no trailing slash before ?aadOptscim062020 and the Secret Token matches exactly what Bifrost generated. Rotate the token in Bifrost and update Entra if needed.

Removed app roles are still on the user in Bifrost - check that the Tenant URL ends with ?aadOptscim062020. After adding it, click Restart provisioning. The next scheduled cycle replaces each user's roles with their current assignments. On-demand provisioning ignores the flag.

Users are provisioned but have no role - SCIM provisions the user record; role assignment comes from attribute mappings in the OIDC provider. Confirm your Attribute-to-Role mappings are configured and the relevant claims are present in the JWT at login time.

Custom attribute is not arriving in Bifrost - confirm the SCIM attribute name in Entra's mapping and Bifrost's SCIM Attribute setting match exactly (case-sensitive). Verify the mapping was saved under Provision Microsoft Entra ID Users.

Group membership is not syncing - groups must be assigned to the Enterprise Application and provisioning scope must include groups. Check that Provision Microsoft Entra ID Groups is enabled under Mappings.

Users are stuck in "Pending" - this is normal during the initial cycle for large directories. Check the Provisioning logs under Monitoring in the Provisioning tab for per-user status and any errors.
