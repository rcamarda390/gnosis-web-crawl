---
title: "Targets and selectors: Autogroups (cont. 6)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/targets-and-selectors.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Targets and selectors: Autogroups (cont. 6)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-5.md
---

# Targets and selectors

> Source: https://tailscale.com/docs/reference/targets-and-selectors.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Targets and selectors: Autogroups (cont. 6).

## Autogroups (cont. 6)

| Location                                                                                          | Allowed                   |
| ----------------------------------------------------------------------------------------------------- | ----------------------------- |
| SSH source ([src][docs-acl-ssh])                                                                    | No                            |
| SSH destination ([dst][docs-acl-ssh])                                                               | [Restricted][ar-restrictions] |
| Access control source (src)Includes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls].      | No                            |
| Access control destination (dst)Includes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls]. | [Restricted][ar-restrictions] |
| Node attribute target ([nodeAttr][docs-acl-nodeattrs])                                              | No                            |
| Tag owner ([tagOwner][docs-acl-tag-owners])                                                         | No                            |
| Group ([group][docs-acl-groups])                                                                    | No                            |
| IP set ([ipset][docs-ipsets])                                                                       | No                            |
| Auto approver ([autoApprover][docs-acl-autoapprovers])                                              | No                            |
| Via (via)Route filtering in grants                                                                  | No                            |

#### autogroup:shared

autogroup:shared is an autogroup that includes all devices that belong to users who have accepted a [sharing][docs-sharing] invitation to your tailnet.

## Autogroups (cont. 7)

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

#### autogroup:tagged

autogroup:tagged is an autogroup that includes all devices that have at least one tag.

Review the following table to understand where and how you can this selector. The Location column indicates the location in tailnet policy file and the Allowed column indicates whether you can use the target in that location.
