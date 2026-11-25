---
title: "Targets and selectors: Explicit selector (cont. 4)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/targets-and-selectors.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Targets and selectors: Explicit selector (cont. 4)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-8.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-10.md
---

# Targets and selectors

> Source: https://tailscale.com/docs/reference/targets-and-selectors.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Targets and selectors: Explicit selector (cont. 4).

## Explicit selector (cont. 4)

| Location                                                                                          | Allowed |
| ----------------------------------------------------------------------------------------------------- | ----------- |
| SSH source ([src][docs-acl-ssh])                                                                    | Yes         |
| SSH destination ([dst][docs-acl-ssh])                                                               | No          |
| Access control source (src)Includes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls].      | Yes         |
| Access control destination (dst)Includes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls]. | Yes         |
| Node attribute target ([nodeAttr][docs-acl-nodeattrs])                                              | No          |
| Tag owner ([tagOwner][docs-acl-tag-owners])                                                         | Yes         |
| Group ([group][docs-acl-groups])                                                                    | No          |
| IP set ([ipset][docs-ipsets])                                                                       | Yes         |
| Auto approver ([autoApprover][docs-acl-autoapprovers])                                              | No          |
| Via (via)Route filtering in grants                                                                  | No          |

#### Service

You can reference a specific [Tailscale Service][docs-tailscale-services] by its name. For example, svc:web-server or svc:printer.

Review the following table to understand where and how you can this selector. The Location column indicates the location in tailnet policy file and the Allowed column indicates whether you can use the target in that location.

## Explicit selector (cont. 5)

| Location                                                                                          | Allowed |
| ----------------------------------------------------------------------------------------------------- | ----------- |
| SSH source ([src][docs-acl-ssh])                                                                    | No          |
| SSH destination ([dst][docs-acl-ssh])                                                               | No          |
| Access control source (src)Includes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls].      | No          |
| Access control destination (dst)Includes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls]. | Yes         |
| Node attribute target ([nodeAttr][docs-acl-nodeattrs])                                              | No          |
| Tag owner ([tagOwner][docs-acl-tag-owners])                                                         | No          |
| Group ([group][docs-acl-groups])                                                                    | No          |
| IP set ([ipset][docs-ipsets])                                                                       | No          |
| Auto approver ([autoApprover][docs-acl-autoapprovers])                                              | Yes         |
| Via (via)Route filtering in grants                                                                  | No          |
