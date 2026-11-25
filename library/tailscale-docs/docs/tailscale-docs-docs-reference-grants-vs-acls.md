---
title: "Grants vs. ACLs"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/grants-vs-acls.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Grants vs. ACLs."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-grants-vs-acls-2.md
---

# Grants vs. ACLs

> Source: https://tailscale.com/docs/reference/grants-vs-acls.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Grants vs. ACLs.

Last validated Aug 1, 2025

Tailscale offers two methods for defining access controls in your tailnet: Access control lists ([ACLs][docs-acls]) and [grants][docs-grants]. Both methods follow a deny-by-default principle and exist in the [tailnet policy file][docs-tailnet-policy-file] using a declarative [huJSON syntax][xt-wiki-json]. This document compares these two methods, exploring their capabilities, limitations, and appropriate use cases.

The following table provides a concise overview of the key differences between these two access control methods, highlighting how grants offer a more modern, flexible approach to security management. This comparison serves as a framework for the more detailed explanations that follow in subsequent sections.

| Feature                    | ACLs                                               | Grants                                           |
| :------------------------- | :------------------------------------------------- | :----------------------------------------------- |
| Access control methodology | Network layer only                                 | Network and application layers                   |
| Default action             | Always requires explicit "accept" action         | Implied accept                                   |
| Format                     | Separate fields for network destinations and ports | Cleaner separation of destinations and protocols |
| Application capabilities   | No                                                 | Yes                                              |
| Routing awareness          | No                                                 | Yes (with the via field)                       |
| Device posture support     | Yes                                                | Yes                                              |

## Grants vs. ACLs (continued 1)

> Note:
>
> Grants are *feature complete* with ACLs, which means they have all the capabilities of ACLs. The primary difference is that grants will continue to receive new features and improvements, while ACLs will not.

## Comparison

The evolution from ACLs to grants represents a shift in how Tailscale approaches [access control][docs-access-control]. This section explores the philosophical and architectural differences between these two methods, tracing how Tailscale's access control model has matured from a traditional network-centric approach to a more sophisticated system that bridges network and application security. Understanding these conceptual differences provides important context for appreciating why grants have become the recommended approach for modern tailnet deployments.

## ACLs

ACLs have been a foundation of Tailscale's access control methodology since the platform's inception. ACLs operate exclusively at the network layer, controlling which devices can communicate with each other and over which ports and protocols. The ACL system follows an explicit deny-by-default principle, requiring administrators to specifically allow each connection type.

As organizations increasingly need more nuanced access policies that extend beyond network connectivity, ACLs alone can become insufficient for modern access control requirements.

For more information, refer to the [ACL syntax reference][docs-policy-syntax].
