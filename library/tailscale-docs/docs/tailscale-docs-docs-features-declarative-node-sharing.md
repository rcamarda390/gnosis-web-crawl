---
title: "Declarative node sharing"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/declarative-node-sharing.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Declarative node sharing."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-declarative-node-sharing-2.md
---

# Declarative node sharing

> Source: https://tailscale.com/docs/features/declarative-node-sharing.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Declarative node sharing.

Last validated Aug 26, 2026

> Note: Declarative node sharing is currently in alpha.

Declarative node sharing lets you give users and devices across multiple trusted tailnets access to resources in your tailnet, including monitoring systems, build servers, or development environments. You can do this by defining sharing relationships in the [tailnet policy file][docs-tailnet-policy-file].

You can use declarative node sharing when your organization operates multiple trusted tailnets and needs to provide access between them. For example:

* Share centralized infrastructure: Give users in separate tailnets access to shared infrastructure or applications, such as monitoring or development resources.
* Connect business units or acquired organizations: Share selected resources between tailnets operated by different teams, subsidiaries, or acquired companies while keeping each tailnet independently administered.
* Support machine-to-machine access: Let tagged devices in one tailnet access resources in another tailnet through policy.

Unlike [link-based node sharing][docs-sharing], which shares individual nodes with individual users, declarative node sharing works at the policy level. Administrators use policy to control which resources they share across tailnet boundaries, without managing each node share individually.

> Warning:
>
> Declarative node sharing assumes, but does not establish, a trust relationship between the administrators of both tailnets. Do not use it to share resources with unknown or untrusted tailnets.
>
> If you only need to share an individual machine with a specific user outside your tailnet, use [link-based node sharing][docs-sharing] instead.

## How it works

Declarative node sharing uses a double opt-in model: an administrator configures each tailnet's policy file, and access takes effect only once both sides are in place.

Each tailnet has a distinct role:

* The receiving tailnet controls which of its local groups and [tags][docs-tags] an external tailnet is allowed to reference.
* The sharing tailnet writes [grants][docs-grants] that give those external groups or tags access to specific local resources.

## Before you begin

Complete the following before you configure declarative node sharing:

* Exchange tailnet IDs with the administrator of the other tailnet. You can retrieve a tailnet ID from the [General](https://console.tailscale.com/admin/settings/general) page of the admin console, in the Unique IDs section.
* Identify which groups and tags in the receiving tailnet should gain access to the shared nodes. Declarative node sharing can reference only groups and tags defined in the receiving tailnet's policy file. You cannot directly reference synced groups, such as SCIM or Google groups. To grant access to users in a synced group, add those users to a group defined in the receiving tailnet's policy file, and reference that group instead.

## Access declarative node sharing

To use declarative node sharing, update the tailnet policy file in the admin console.

1. Open the [General](https://console.tailscale.com/admin/settings/general) page of the admin console.
2. Go to Feature previews.
3. Next to Declarative Node Sharing, select Manage in policy.
4. Continue with the guidance below to update the tailnet policy file.
