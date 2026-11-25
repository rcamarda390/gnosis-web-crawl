---
title: "Tailnet policy file"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailnet-policy-file.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailnet policy file."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-policy-file-2.md
---

# Tailnet policy file

> Source: https://tailscale.com/docs/features/tailnet-policy-file.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailnet policy file.

Last validated May 21, 2025

The tailnet policy file is a centralized [human JSON (HuJSON)][xt-hujson] configuration file that stores parameters, policies, and settings for your Tailscale network (known as a tailnet). [Owners, Admins, and Network admins](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) can manage your tailnet policy file from the Tailscale admin console. You can also manage the tailnet policy file with [GitOps][docs-gitops] using GitHub, GitLab, or Bitbucket.

The tailnet policy file is organized into multiple top-level [sections][ar-sections], each offering different functionality. You can use the various sections of the tailnet policy file to:

* Define named groupings of users, devices, and network segments with [tags][docs-tags], [groups][docs-targets-groups], and [IP sets][docs-ipsets].
* Define access control policies at the [network layer][docs-osi-l3] using [ACLs][docs-acls].
* Define access control policies at the [network layer][docs-osi-l3] and [application layer][docs-osi-l7] using [grants][docs-grants].
* Assign aliases to IP addresses and [subnets][docs-subnets] (using the hosts section).
* Define [device posture][docs-device-posture] rules.
* Specify who can use [Tailscale SSH][docs-tailscale-ssh].

- Specify who can use which [tags][docs-tags] to authenticate devices.
- Specify who can bypass the approval process to advertise [subnet routers][docs-subnets] and [exit nodes][docs-exit-nodes].
- Apply additional attributes called [node attributes][docs-nodeattr-syntax] to devices and users.
- Write tests to make assertions about access policies ([ACLs][docs-acls] and [Tailscale SSH][docs-tailscale-ssh]) that should not change.
- Define tailnet-wide policy options (such as disabling IPv4).

## Tailnet policy file (continued 1)

Using the different sections of the tailnet policy file in unison lets you manage your tailnet in a modular and fine-grained manner. For example, you can define a custom group of users, then create an access control policy to specify how the users in that group can traverse the resources in your tailnet.

## Sections

The following table provides an overview of each top-level section of the tailnet policy file.

| Section         | Name                        | What it's for                                                                                                                                                          | Resources                                       |
| --------------- | --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| acls          | Access control lists (ACLs) | Create network-level access control policies.                                                                                                                          | [Syntax reference →][docs-acls-syntax]          |
| autoApprovers | Auto approvers              | Specify who can bypass the approval process to advertise [subnet routers][docs-subnets], and [exit nodes][docs-exit-nodes], and [app connectors][docs-app-connectors]. | [Syntax reference →][docs-autoapprovers-syntax] |
| grants        | Grants                      | Define network-level and application-level access control policies.                                                                                                    | [Syntax reference →][docs-grants-syntax]        |
| groups        | Groups                      | Define named groups of users, devices, and subnets to target in access control policies and other definitions.                                                         | [Syntax reference →][docs-groups-syntax]        |
| hosts         | Hosts                       | Define named aliases for devices and subnets.                                                                                                                          | [Syntax reference →][docs-hosts-syntax]         |
