---
title: "Tailnet policy file: Sections (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailnet-policy-file.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailnet policy file: Sections (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-policy-file.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-policy-file-3.md
---

# Tailnet policy file

> Source: https://tailscale.com/docs/features/tailnet-policy-file.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailnet policy file: Sections (cont. 1).

## Sections (cont. 1)

| Section         | Name                        | What it's for                                                                                                                                                          | Resources                                       |
| --------------- | --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| ipsets        | IP sets                     | Define [named network segments][docs-ipsets] to target in access control policies and other definitions.                                                               | [Syntax reference →][docs-ipsets-syntax]        |
| nodeAttr      | Node attributes             | Apply additional attributes to devices and users.                                                                                                                      | [Syntax reference →][docs-nodeattr-syntax]      |
| postures      | Device posture policies     | Define [device posture][docs-device-posture] rules to target in access control policies.                                                                               | [Syntax reference →][docs-postures-syntax]      |
| ssh           | Tailscale SSH               | Specify who can use [Tailscale SSH][docs-tailscale-ssh].                                                                                                               | [Syntax reference →][docs-ssh-syntax]           |
| sshTests      | Tailscale SSH tests         | Write tests to make assertions about [Tailscale SSH][docs-tailscale-ssh] that should not change.                                                                       | [Syntax reference →][docs-ssh-tests-syntax]     |

## Sections (cont. 2)

| Section         | Name                        | What it's for                                                                                                                                                          | Resources                                       |
| --------------- | --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| tagOwners     | Tag owners                  | Define who can assign which [tags][docs-tags] to devices in your tailnet.                                                                                              | [Syntax reference →][docs-tag-owners-syntax]    |
| tests         | Access control tests        | Write tests to make assertions about access policies ([ACLs][docs-acls] and network-level [grants][docs-grants]) that should not change.                               | [Syntax reference →][docs-acl-tests-syntax]     |

There's also additional sections for [network policy options][docs-network-policy-options], such as disabling IPv4 and customizing the [DERP][docs-derp-servers] map. In most cases, these settings are unnecessary.
