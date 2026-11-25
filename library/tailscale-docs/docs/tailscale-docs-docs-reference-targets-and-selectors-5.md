---
title: "Targets and selectors: Autogroups (cont. 8)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/targets-and-selectors.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Targets and selectors: Autogroups (cont. 8)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-6.md
---

# Targets and selectors

> Source: https://tailscale.com/docs/reference/targets-and-selectors.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Targets and selectors: Autogroups (cont. 8).

## Autogroups (cont. 8)

| Location                                                                                          | Allowed                   |
| ----------------------------------------------------------------------------------------------------- | ----------------------------- |
| SSH source ([src][docs-acl-ssh])                                                                    | [Restricted][ar-restrictions] |
| SSH destination ([dst][docs-acl-ssh])                                                               | Yes                           |
| Access control source (src)Includes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls].      | Yes                           |
| Access control destination (dst)Includes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls]. | Yes                           |
| Node attribute target ([nodeAttr][docs-acl-nodeattrs])                                              | Yes                           |
| Tag owner ([tagOwner][docs-acl-tag-owners])                                                         | Yes                           |
| Group ([group][docs-acl-groups])                                                                    | No                            |
| IP set ([ipset][docs-ipsets])                                                                       | No                            |
| Auto approver ([autoApprover][docs-acl-autoapprovers])                                              | Yes                           |
| Via (via)Route filtering in grants                                                                  | No                            |

#### autogroup:<role>

autogroup:<role> is an autogroup that includes all members in the tailnet with a specific [role](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md).

## Autogroups (cont. 9)

Review the following table to understand where and how you can this selector. The Location column indicates the location in tailnet policy file and the Allowed column indicates whether you can use the target in that location.

## Autogroups (cont. 10)

| Location                                                                                          | Allowed                                          |
| ----------------------------------------------------------------------------------------------------- | ---------------------------------------------------- |
| SSH source ([src][docs-acl-ssh])                                                                    | [Restricted][ar-restrictions] for autogroup:member |
| SSH destination ([dst][docs-acl-ssh])                                                               | No                                                   |
| Access control source (src)Includes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls].      | Yes                                                  |
| Access control destination (dst)Includes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls]. | Yes                                                  |
| Node attribute target ([nodeAttr][docs-acl-nodeattrs])                                              | Yes                                                  |
| Tag owner ([tagOwner][docs-acl-tag-owners])                                                         | Yes                                                  |
| Group ([group][docs-acl-groups])                                                                    | No                                                   |
| IP set ([ipset][docs-ipsets])                                                                       | No                                                   |
| Auto approver ([autoApprover][docs-acl-autoapprovers])                                              | Yes                                                  |
| Via (via)Route filtering in grants                                                                  | No                                                   |
