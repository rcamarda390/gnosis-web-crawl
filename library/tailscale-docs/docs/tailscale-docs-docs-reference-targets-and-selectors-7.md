---
title: "Targets and selectors: Explicit selector"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/targets-and-selectors.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Targets and selectors: Explicit selector."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-6.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-8.md
---

# Targets and selectors

> Source: https://tailscale.com/docs/reference/targets-and-selectors.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Targets and selectors: Explicit selector.

## Explicit selector

An explicit selector is a target not created by a [group][ar-groups], [tag][ar-tags], or [IP set][ar-ipsets].

| Target                              | Description                                                             | Example                                           |
| --------------------------------------- | --------------------------------------------------------------------------- | ----------------------------------------------------- |
| [IP address][ar-ip-address]             | Select a device by its IP address.                                          | 192.0.2.2                                           |
| [Host alias][ar-host-alias]             | Select a device by user-defined [host alias][docs-acl-hosts].               | host:sql-server-1                                   |
| [IP address range][ar-ip-address-range] | Select an explicit range of IP addresses.                                   | 198.51.100.5-198.51.100.10                          |
| CIDR                                    | Select a range of IP addresses by the CIDR address.                         | 203.0.113.0/24                                      |
| [User][ar-user]                         | Select a specific user by their email address, Passkey, or GitHub username. | user@company.com, user@passkey, username@github |
| [Tailscale Service][ar-service]         | Select a specific Tailscale Service by its name.                            | svc:web-server                                      |

Review the following sections to understand where and how you can use explicit selectors.

#### IP address

You can use an IP address to select a specific device in your tailnet. For example, 192.0.2.2.

Review the following table to understand where and how you can this selector. The Location column indicates the location in tailnet policy file and the Allowed column indicates whether you can use the target in that location.

## Explicit selector (cont. 1)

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

#### Host alias

You can use a host alias to select a device by its user-defined alias. For example, host:sql-server-1.

Review the following table to understand where and how you can this selector. The Location column indicates the location in tailnet policy file and the Allowed column indicates whether you can use the target in that location.
