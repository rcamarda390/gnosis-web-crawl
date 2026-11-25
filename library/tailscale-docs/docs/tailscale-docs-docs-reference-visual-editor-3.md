---
title: "Visual policy editor reference: Tags"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/visual-editor.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Visual policy editor reference: Tags."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-visual-editor.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-visual-editor-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-visual-editor-4.md
---

# Visual policy editor reference

> Source: https://tailscale.com/docs/reference/visual-editor.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual policy editor reference: Tags.

## Tags

Tags tab showing two defined tags: tag:example owned by autogroup:admin, and tag:mytag owned by autogroup:admin and ostrich.zebra@example.com.

[Tags][docs-tags] organize non-user devices like servers into functional groups for use in access control policies. Tags let you group devices by function, environment, or any other logical categorization. Unlike user-based groups, tags apply to devices and persist across authentication sessions.

The tags table displays all defined tags with their owners. You can use the search field above the table to filter the results by tag name or owner.

> Note:
>
> By default [Owners, Admins, and Network admins](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) are tag owners for all tags.properties.

### Add a tag

Create tag form with fields for tag name and tag owners selection.

\[Missing snippet: tags\_add.mdx]

### Edit a tag

Edit tag form showing fields for modifying tag name and owners.

\[Missing snippet: tags\_edit.mdx]

### Delete a tag

\[Missing snippet: tags\_delete.mdx]

> Warning:
>
> Deleting a tag removes it from all devices, potentially affecting access control rules that reference it.

## IP sets

IP sets tab displaying ipset:databases with three IP addresses added: 100.100.106.101, 100.100.106.103, and 100.100.106.104.

[IP sets][docs-ipsets] are collections of IP addresses, hosts, and subnets to use in access control policies. They improve policy management by letting you reference groups of network addresses with a single identifier. IP sets support composition, letting you build complex network definitions from simpler components.

IP sets support composition through Add and Remove operations. Start with broad inclusions using Add, then refine the set using Remove to exclude specific ranges. This approach lets you create flexible network segmentation without duplicating IP definitions.

For example, you might add 10.0.0.0/8 to include your entire private network, then remove 10.0.1.0/24 to exclude a specific subnet. This composition model helps maintain complex policies as your infrastructure evolves.

### Add an IP set

Create IP set form with fields for name and targets to add or remove from the set.

\[Missing snippet: ip\_sets\_add.mdx]

### Edit an IP set

\[Missing snippet: ip\_sets\_edit.mdx]

### Delete an IP set

\[Missing snippet: ip\_sets\_delete.mdx]

## Hosts

Hosts tab showing one host definition: 'ahost' mapped to IP address 100.100.100.105.

[Hosts][docs-policy-syntax-hosts] create friendly names for IP addresses and CIDR ranges. This improves policy readability by replacing numeric addresses with meaningful identifiers. Instead of remembering that 192.168.1.100 is your database server, you can reference it as database-primary throughout your policies.

You can use host definitions in access rules, IP sets, and other policy components that accept IP addresses. The hosts table displays all defined hosts with their associated IP addresses for quick reference. Host names make your policies self-documenting and reduce errors from mistyped IP addresses.

### Add a host

Create host form with fields for host name and IP address or CIDR range.

\[Missing snippet: hosts\_add.mdx]

### Edit a host

Edit host form showing fields for modifying host name and IP address.

\[Missing snippet: hosts\_edit.mdx]

### Delete a host

\[Missing snippet: hosts\_delete.mdx]
