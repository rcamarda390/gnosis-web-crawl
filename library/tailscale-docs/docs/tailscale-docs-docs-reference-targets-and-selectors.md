---
title: "Targets and selectors"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/targets-and-selectors.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Targets and selectors."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-targets-and-selectors-2.md
---

# Targets and selectors

> Source: https://tailscale.com/docs/reference/targets-and-selectors.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Targets and selectors.

Last validated Jan 5, 2026

A target (or selector) is an identifier you use to identify users, devices, or subnets in the [tailnet policy file][docs-tailnet-policy-file]. In most cases, you'll use targets to select the source or destination of an [access control][docs-access-control] policy. Targets can select one or many devices, users, or [network segments][docs-subnets]. For example, tag:sql-server is a target you can use to select all devices [tagged][docs-tags] with sql-server, and 192.0.2.23 is a target that only selects the device using the IP address 192.0.2.23.

Use the page as a reference for the various [types of targets][ar-types], when you can use them, and their [restrictions][ar-restrictions].

## Types

There are three primary types of targets: [autogroups][ar-autogroups], [explicit selectors][ar-explicit-selectors], and [custom selectors][ar-custom-targets].

## Autogroups

An [autogroup][docs-autogroups] is a type of built-in target that automatically groups devices, users, or IP addresses based on specific criteria. They let you select dynamic sets of users, devices, or routes that might be challenging or even impossible to select by other means. For example, autogroup:member is an autogroup that includes all members of your tailnet.

## Autogroups (cont. 1)

| Autogroup                                    | Description                                                                                                                                            |
| ------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [autogroup:danger-all][ar-autogroupdanger-all] | Includes all devices, even those outside your tailnet. Use this target with caution—it could expose your tailnet to security risks or unexpected behavior. |
| [autogroup:internet][ar-autogroupinternet]     | Includes all public IP addresses.                                                                                                                          |
| [autogroup:self][ar-autogroupself]             | Includes all devices owned by the same user. This is a special autogroup that you can use to allow devices owned by the same user to access one another.   |
| [autogroup:shared][ar-autogroupshared]         | Includes all devices that belong to users who have accepted a [sharing][docs-sharing] invitation to your tailnet.                                          |
| [autogroup:tagged][ar-autogrouptagged]         | Includes all devices that have at least one tag.                                                                                                           |
| [autogroup:member][ar-autogrouprole]           | Includes all members of the tailnet.                                                                                                                       |
| [autogroup:owner][ar-autogrouprole]            | Includes all members in the tailnet with the Owner role.                                                                                                   |
