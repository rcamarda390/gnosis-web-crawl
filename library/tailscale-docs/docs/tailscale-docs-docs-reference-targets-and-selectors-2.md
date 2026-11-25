---
title: "Targets and selectors: Autogroups (cont. 2)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/targets-and-selectors.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Targets and selectors: Autogroups (cont. 2)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-3.md
---

# Targets and selectors

> Source: https://tailscale.com/docs/reference/targets-and-selectors.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Targets and selectors: Autogroups (cont. 2).

## Autogroups (cont. 2)

| Autogroup                                    | Description                                                                                                                                            |
| ------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [autogroup:admin][ar-autogrouprole]            | Includes all members in the tailnet with the Admin role.                                                                                                   |
| [autogroup:it-admin][ar-autogrouprole]         | Includes all members in the tailnet with the IT admin role.                                                                                                |
| [autogroup:billing-admin][ar-autogrouprole]    | Includes all members in the tailnet with the Billing admin role.                                                                                           |
| [autogroup:network-admin][ar-autogrouprole]    | Includes all members in the tailnet with the Network admin role.                                                                                           |
| [autogroup:auditor][ar-autogrouprole]          | Includes all members in the tailnet with the Auditor role.                                                                                                 |

Review the following tables to understand where and how you can use each autogroup.

#### autogroup:danger-all

autogroup:danger-all is a special (and dangerous) autogroup that includes all devices, even those outside your tailnet.

> Danger:
>
> Tailscale does not recommend using this autogroup because it exposes your tailnet to unnecessary security risks. It's only available for backward compatibility reasons.

## Autogroups (cont. 3)

Review the following table to understand where and how you can this selector. The Location column indicates the location in tailnet policy file and the Allowed column indicates whether you can use the target in that location.

| Location                                                                                          | Allowed |
| ----------------------------------------------------------------------------------------------------- | ----------- |
| SSH source ([src][docs-acl-ssh])                                                                    | No          |
| SSH destination ([dst][docs-acl-ssh])                                                               | No          |
| Access control source (src)Includes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls].      | Yes         |
| Access control destination (dst)Includes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls]. | No          |
| Node attribute target ([nodeAttr][docs-acl-nodeattrs])                                              | No          |
| Tag owner ([tagOwner][docs-acl-tag-owners])                                                         | No          |
| Group ([group][docs-acl-groups])                                                                    | No          |
| IP set ([ipset][docs-ipsets])                                                                       | No          |
| Auto approver ([autoApprover][docs-acl-autoapprovers])                                              | No          |
| Via (via)Route filtering in grants                                                                  | No          |

#### autogroup:internet

autogroup:internet is an autogroup that includes all public IP addresses.
