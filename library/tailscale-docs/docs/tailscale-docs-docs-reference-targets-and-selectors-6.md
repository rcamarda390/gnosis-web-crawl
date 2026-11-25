---
title: "Targets and selectors: Synced groups"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/targets-and-selectors.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Targets and selectors: Synced groups."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-5.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-7.md
---

# Targets and selectors

> Source: https://tailscale.com/docs/reference/targets-and-selectors.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Targets and selectors: Synced groups.

## Synced groups

Synced groups are collections of users and devices [provisioned][docs-user-group-provisioning] from an identity provider such as [Google Workspace][docs-sso-google-sync], [Okta][docs-sso-okta-sync], or [Microsoft Active Directory][docs-sso-entra-sync].

Review the following table to understand where and how you can this selector. The Location column indicates the location in tailnet policy file and the Allowed column indicates whether you can use the target in that location.

| Location                                                | Allowed |
| ----------------------------------------------------------- | ----------- |
| Access control source (src)Includes grants and ACLs.      | Yes         |
| Access control destination (dst)Includes grants and ACLs. | Yes         |
| Tag owner (tagOwners)                                     | Yes         |
| Node attribute target (nodeAttr)                          | Yes         |
| Auto approver (autoApprover)                              | Yes         |
| IP sets (ipsets)                                          | No          |
| Via (via)Route filtering in grants                        | No          |

## Other built-in targets

The following table documents unusual [autogroups][ar-autogroups] and other built-in targets.

| Target             | Description                                                                                                                                                                                                                   |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| localpart:*@<domain> | Includes all members with email addresses in the specified <domain>. It's only valid as an [SSH source][docs-acl-ssh].                                                                                                          |
| autogroup:nonroot    | This is a special [autogroup][ar-autogroups] that applies to SSH users. You can only use it to specify that a user can log in as any user except root. It's not allowed in the source (src) or destination (dst) definitions. |
