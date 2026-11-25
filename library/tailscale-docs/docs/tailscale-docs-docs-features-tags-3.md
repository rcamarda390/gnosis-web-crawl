---
title: "Group devices with tags: Tags in the Tailscale ecosystem"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tags.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Group devices with tags: Tags in the Tailscale ecosystem."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags-4.md
---

# Group devices with tags

> Source: https://tailscale.com/docs/features/tags.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Group devices with tags: Tags in the Tailscale ecosystem.

## Tags in the Tailscale ecosystem

Like many aspects of a tailnet, you can define and manage tags in the tailnet policy file. While limitations prevent you from using them to authenticate end-user devices, they work seamlessly with nearly every other Tailscale feature, including exit nodes, subnet routers, app connectors, access control lists, and grants.

## Exit nodes

Using a device as an [exit node][docs-exit-nodes] means that other tailnet devices can choose to route all their internet traffic through that device. Routing all traffic through an exit node lets you encrypt internet traffic and access internal networks. For example, you could run a device as an exit node in a corporate office. That way, employees can access the corporate office's internal network when they use that exit node. Although end-user devices can function as exit nodes, it's more common for exit nodes to use a tag-based identity.

## Subnet routers

A [subnet router][docs-subnets] is a tailnet device you use to advertise subnet routes to the rest of your tailnet. They're a great way to add entire subnets to your tailnet without installing the Tailscale client to any of the devices (except the subnet router). Although end-user devices can function as subnet routers, it's more common for subnet routers to use a tag-based identity.

## App connectors

An [app connector][docs-app-connectors] is a device that routes app-specific traffic in your tailnet. A device running as an app connector is strictly a service-based device. As a result, you must use a tag-based identity to authenticate a device you plan to use as an app connector.

## Access controls

You can use tags to select and target service-based devices in your tailnet to create access control policies using ACLs and grants. Because Tailscale can identify tagged devices by any one of their assigned tags, the access control policies that apply to a device with many tags could become complex. As a result, it's best practice to maintain clear documentation of how you leverage and manage tags in your tailnet.

#### ACLs

You can use tags as part of [access control lists (ACLs)][docs-acls] to make it easier to manage which types of devices should be able to communicate. For example, you might use a tag named tag:prod for production servers and production databases, then allow all devices with the tag:prod tag to communicate with each other.

The following example [tailnet policy file][docs-tailnet-policy-file] lets all devices tagged tag:prod communicate with each other.

```json
{
  "acls": [
    {
      "action": "accept",
      "src": ["tag:prod"],
      "dst": ["tag:prod:*"],
    },
  ],
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

You can also ensure that the ACLs for your tagged devices work as expected with [tests][docs-policy-syntax-tests], which verify your tailnet policy file before saving and applying it.

For example, to verify that your tailnet policy file lets users in the tag:sre group to access devices tagged tag:prod, you might write an ACL like the following example:

```json
"tests": [
  {
    "src": "group:sre",
    "accept": ["tag:prod:1234"],
  },
],
```

\[Missing snippet: visual\_policy\_editor.mdx]

#### Grants

Like ACLs, you can use tags in grants to target a group of tagged devices. The following example grants devices with the tag:prod tag access to devices with the tag:tailsql tag.

```json
{
  "grants": [
    {
      "src": ["tag:prod"],
      "dst": ["tag:tailsql"],
      "ip": ["*"]
    }
  ]
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

## Autogroups

[Autogroups][docs-targets] are pre-defined groups of devices in your tailnet that would be difficult to create as custom groups. One of these autogroups is autogroup:tagged, which selects all devices with a tag-based identity.

You cannot use autogroup:tagged to define an IP set or a custom group.
