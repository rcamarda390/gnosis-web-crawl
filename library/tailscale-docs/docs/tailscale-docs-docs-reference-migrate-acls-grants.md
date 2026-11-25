---
title: "Migrate from ACLs to grants"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/migrate-acls-grants.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Migrate from ACLs to grants."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-migrate-acls-grants-2.md
---

# Migrate from ACLs to grants

> Source: https://tailscale.com/docs/reference/migrate-acls-grants.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate from ACLs to grants.

Last validated Mar 13, 2026

The [tailnet policy file][docs-tailnet-policy-file] is the foundation for defining who can access what in your Tailscale network (known as a [tailnet][docs-tailnet]), controlling [device connections][docs-connect-to-devices], and managing [logical groupings and assignments][docs-targets]. Traditionally, access control lists ([ACLs][docs-acls]) have been the primary method for defining these permissions at the network layer. However, Tailscale has introduced a more powerful and flexible system called [grants][docs-grants]. While ACLs will continue to function indefinitely, the recommended best practice is to prefer grants. This guide walks you through the process of migrating from ACLs to grants. It also explains the benefits, provides conversion examples, and offers best practices to ensure a smooth transition.

\[Missing snippet: visual\_policy\_editor.mdx]

## Understanding the differences

ACLs and grants both use a [least privilege][ln-principle-of-least-privilege] and [deny-by-default][xt-wiki-deny-by-default] approach, but grants provide several advantages.

ACLs focus primarily on network layer permissions, using a syntax that combines destinations and ports into a single field. Each ACL entry also requires an explicit action field, even though accept is the only possible value. This structure can become more complex and difficult to read as your tailnet grows.

Grants, on the other hand, expand upon ACLs by unifying network and application layer capabilities under a shared syntax. They also separate destinations and ports/protocols into distinct fields for better readability and eliminate the redundant action field.

For more information, refer to [grants vs. ACLs][docs-grants-vs-acls].

## Benefits of migrating to grants

Migrating to grants offers several benefits:

* Network and application level permissions: The most significant advantage of grants is their ability to control both network and application layer access. While ACLs can only determine if a connection is allowed at the network level, grants can specify what actions are permitted in applications running at the destination once that connection is established.
* More intuitive syntax: Grants provide a more intuitive and consistent syntax. By separating the destination and port specifications, they make your tailnet policy file easier to read, write, and maintain.
* Routing awareness: The [via][docs-via] field in grants gives the ability to control how traffic flows through subnet routers, exit nodes, or app connectors on its way to the destination. This means you can control not only who can access what, but also how that access is routed.
