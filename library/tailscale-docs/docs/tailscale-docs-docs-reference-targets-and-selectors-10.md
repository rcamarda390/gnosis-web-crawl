---
title: "Targets and selectors: Custom targets"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/targets-and-selectors.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Targets and selectors: Custom targets."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-9.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-11.md
---

# Targets and selectors

> Source: https://tailscale.com/docs/reference/targets-and-selectors.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Targets and selectors: Custom targets.

## Custom targets

A custom target is a selection of one or more users, devices, or IP addresses that you create using an explicit selector, [group][ar-groups], [tag][ar-tags], or [IP set][ar-ipsets].

#### Groups

[Groups][docs-grants] are selections of users or devices. You can use groups to create custom collections of users or devices to target in policies. For example, you might have a prod group that includes all devices in your production environment. Review the following table to understand where and how you can use groups.

Review the following table to understand where and how you can this selector. The Location column indicates the location in tailnet policy file and the Allowed column indicates whether you can use the target in that location.

| Location                                             | Allowed                   |
| -------------------------------------------------------- | ----------------------------- |
| SSH source ([src][docs-acl-ssh])                       | [Restricted][ar-restrictions] |
| SSH destination ([dst][docs-acl-ssh])                  | No                            |
| Access control source (src)                            | Yes                           |
| Access control destination (dst)                       | Yes                           |
| Node attribute target ([nodeAttr][docs-acl-nodeattrs]) | Yes                           |
| Tag owner ([tagOwner][docs-acl-tag-owners])            | Yes                           |
| Group ([group][docs-acl-groups])                       | No                            |
| IP set ([ipset][docs-ipsets])                          | No                            |
| Auto approver ([autoApprover][docs-acl-autoapprovers]) | Yes                           |
| Via (via)Route filtering in grants                     | No                            |

#### Tags

## Custom targets (cont. 1)

[Tags][docs-tags] are named annotations for non-user devices. You can use tags to create identities for non-user devices, such as those hosting a service or application. For example, you might have a sql tag that you apply to all devices running a SQL server.

Review the following table to understand where and how you can this selector. The Location column indicates the location in tailnet policy file and the Allowed column indicates whether you can use the target in that location.

| Location                                             | Allowed                   |
| -------------------------------------------------------- | ----------------------------- |
| SSH source ([src][docs-acl-ssh])                       | [Restricted][ar-restrictions] |
| SSH destination ([dst][docs-acl-ssh])                  | Yes                           |
| Access control source (src)                            | Yes                           |
| Access control destination (dst)                       | Yes                           |
| Node attribute target ([nodeAttr][docs-acl-nodeattrs]) | Yes                           |
| Tag owner ([tagOwner][docs-acl-tag-owners])            | Yes                           |
| Group ([group][docs-acl-groups])                       | No                            |
| IP set ([ipset][docs-ipsets])                          | No                            |
| Auto approver ([autoApprover][docs-acl-autoapprovers]) | Yes                           |
| Via (via)Route filtering in grants                     | Yes                           |

#### IP sets

[IP sets][docs-ipsets] are collections of IP addresses. You can use IP sets to create custom selections of IP addresses.

Review the following table to understand where and how you can this selector. The Location column indicates the location in tailnet policy file and the Allowed column indicates whether you can use the target in that location.
