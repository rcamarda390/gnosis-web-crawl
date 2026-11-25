---
title: "Targets and selectors: Autogroups (cont. 4)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/targets-and-selectors.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Targets and selectors: Autogroups (cont. 4)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-4.md
---

# Targets and selectors

> Source: https://tailscale.com/docs/reference/targets-and-selectors.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Targets and selectors: Autogroups (cont. 4).

## Autogroups (cont. 4)

> Note:
>
> Technical definition: autogroup:internet is defined as 0.0.0.0/0 and 2000::/3, excluding the following address ranges:
>
> Private:
>
> * 10.0.0.0/8
> * 172.16.0.0/12
> * 192.168.0.0/16
>
> Tailscale (CGNAT):
>
> * 100.64.0.0/10
>
> Link-local:
>
> * 169.254.0.0/16
>
> Tailscale defines autogroup:internet by exclusion. Any address outside the ranges listed above is part of autogroup:internet, even if the address is reserved and never appears on the internet. For example, the IPv4 documentation ranges 192.0.2.0/24, 198.51.100.0/24, and 203.0.113.0/24 ([RFC 5737][xt-rfc-5737]) are part of autogroup:internet. So is the IPv6 documentation range 2001:db8::/32 ([RFC 3849][xt-rfc-3849]).

An access rule whose destination includes any address in this definition makes exit nodes available to the source devices. Refer to [Grant access to use the exit node][docs-exit-nodes-grant-access] for details.

Review the following table to understand where and how you can this selector. The Location column indicates the location in tailnet policy file and the Allowed column indicates whether you can use the target in that location.

## Autogroups (cont. 5)

| Location                                                                                          | Allowed |
| ----------------------------------------------------------------------------------------------------- | ----------- |
| SSH source ([src][docs-acl-ssh])                                                                    | No          |
| SSH destination ([dst][docs-acl-ssh])                                                               | No          |
| Access control source (src)Includes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls].      | No          |
| Access control destination (dst)Includes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls]. | Yes         |
| Node attribute target ([nodeAttr][docs-acl-nodeattrs])                                              | No          |
| Tag owner ([tagOwner][docs-acl-tag-owners])                                                         | No          |
| Group ([group][docs-acl-groups])                                                                    | No          |
| IP set ([ipset][docs-ipsets])                                                                       | Yes         |
| Auto approver ([autoApprover][docs-acl-autoapprovers])                                              | No          |
| Via (via)Route filtering in grants                                                                  | No          |

#### autogroup:self

autogroup:self is an autogroup that includes all devices owned by the same user. You can use this autogroup to allow devices owned by the same user to access one another.

Review the following table to understand where and how you can this selector. The Location column indicates the location in tailnet policy file and the Allowed column indicates whether you can use the target in that location.
