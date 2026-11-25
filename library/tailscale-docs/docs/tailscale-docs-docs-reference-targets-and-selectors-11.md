---
title: "Targets and selectors: Custom targets (cont. 2)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/targets-and-selectors.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Targets and selectors: Custom targets (cont. 2)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-10.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-12.md
---

# Targets and selectors

> Source: https://tailscale.com/docs/reference/targets-and-selectors.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Targets and selectors: Custom targets (cont. 2).

## Custom targets (cont. 2)

| Location                                             | Allowed |
| -------------------------------------------------------- | ----------- |
| SSH source ([src][docs-acl-ssh])                       | No          |
| SSH destination ([dst][docs-acl-ssh])                  | No          |
| Access control source (src)                            | Yes         |
| Access control destination (dst)                       | Yes         |
| Node attribute target ([nodeAttr][docs-acl-nodeattrs]) | No          |
| Tag owner ([tagOwner][docs-acl-tag-owners])            | No          |
| Group ([group][docs-acl-groups])                       | No          |
| IP set ([ipset][docs-ipsets])                          | Yes         |
| Auto approver ([autoApprover][docs-acl-autoapprovers]) | No          |
| Via (via)Route filtering in grants                     | No          |

## Wildcard selectors

The wildcard selector (*) lets you match multiple targets using a single pattern. In the tailnet policy file, the exact behavior of wildcard selectors depends on the context in which you use them. For example, when you use a wildcard selector in the src or dst fields, it matches all Tailscale IP addresses and all approved subnet routes in the tailnet. However, when you use a wildcard selector in the ip field of a grant, it matches all ports and protocols for the targets in the dst field.

Review the following table to understand how wildcard selectors work in different scenarios.

## Wildcard selectors (cont. 1)

| Feature                                                                                    | Context                               | Wildcard behavior                                                                                                                                                                                                                                                                                                                                                                  |
| ------------------------------------------------------------------------------------------ | ------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Access control policiesIncludes [grants][docs-grants] and [ACLs][docs-policy-syntax-acls]. | The src or dst fields             | The * wildcard selector expands to all Tailscale IP addresses and all IP addresses from approved subnet routes. Approved subnet routes include all the IP addresses that subnet routers advertise and approve. The devices at these IP addresses typically don't have Tailscale IP addresses because they don't connect to the tailnet directly (a subnet router connects them). |
