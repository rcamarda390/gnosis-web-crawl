---
title: "Targets and selectors: Explicit selector (cont. 2)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/targets-and-selectors.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Targets and selectors: Explicit selector (cont. 2)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-7.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-9.md
---

# Targets and selectors

> Source: https://tailscale.com/docs/reference/targets-and-selectors.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Targets and selectors: Explicit selector (cont. 2).

## Explicit selector (cont. 2)

| Location                                                                                          | Allowed |
| ----------------------------------------------------------------------------------------------------- | ----------- |
| SSH source ([src][docs-acl-ssh])                                                                    | No          |
| SSH destination ([dst][docs-acl-ssh])                                                               | No          |
| Access control source (src)Includes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls].      | Yes         |
| Access control destination (dst)Includes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls]. | Yes         |
| Node attribute target ([nodeAttr][docs-acl-nodeattrs])                                              | Yes         |
| Tag owner ([tagOwner][docs-acl-tag-owners])                                                         | No          |
| Group ([group][docs-acl-groups])                                                                    | No          |
| IP set ([ipset][docs-ipsets])                                                                       | Yes         |
| Auto approver ([autoApprover][docs-acl-autoapprovers])                                              | No          |
| Via (via)Route filtering in grants                                                                  | No          |

#### IP address range

You can use an IP address range to select a range of IP addresses. For example, 192.0.2.4-192.0.2.12.

Review the following table to understand where and how you can this selector. The Location column indicates the location in tailnet policy file and the Allowed column indicates whether you can use the target in that location.

## Explicit selector (cont. 3)

| Location                                                                                          | Allowed |
| ----------------------------------------------------------------------------------------------------- | ----------- |
| SSH source ([src][docs-acl-ssh])                                                                    | No          |
| SSH destination ([dst][docs-acl-ssh])                                                               | No          |
| Access control source (src)Includes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls].      | No          |
| Access control destination (dst)Includes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls]. | No          |
| Node attribute target ([nodeAttr][docs-acl-nodeattrs])                                              | No          |
| Tag owner ([tagOwner][docs-acl-tag-owners])                                                         | No          |
| Group ([group][docs-acl-groups])                                                                    | No          |
| IP set ([ipset][docs-ipsets])                                                                       | Yes         |
| Auto approver ([autoApprover][docs-acl-autoapprovers])                                              | No          |
| Via (via)Route filtering in grants                                                                  | No          |

#### User

You can reference a specific a user by their email address, Passkey, or GitHub username (depending on how they authenticated their Tailscale account). For example, alice@example.com, alice@github or alice@passkey.

Review the following table to understand where and how you can this selector. The Location column indicates the location in tailnet policy file and the Allowed column indicates whether you can use the target in that location.
