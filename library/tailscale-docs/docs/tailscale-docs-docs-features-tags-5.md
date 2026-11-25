---
title: "Group devices with tags: Define a tag"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tags.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Group devices with tags: Define a tag."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags-6.md
---

# Group devices with tags

> Source: https://tailscale.com/docs/features/tags.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Group devices with tags: Define a tag.

## Define a tag

Before assigning a tag to a device, you must create the tag in the [tailnet policy file][docs-policy-syntax] and define who can use that tag to authenticate devices. You create a tag by defining it in the [tagOwners][docs-policy-syntax-tag-owners] section of the tailnet policy file.

The following example creates the tag tag:server and assigns dave@example.com as the sole owner. Only the tag owner can apply the tag.

```json
{
  "tagOwners": {
    "tag:server": ["dave@example.com"], // dave@example.com can authenticate devices with the tag:server tag
  }
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

Tailscale ignores tag name case and parses all tags in the tailnet policy file as lowercase.

## Define tag owners

You must explicitly define who can use a tag to grant its permissions on a device. You can define tag owners in the [tagOwners][docs-policy-syntax-tag-owners] section of the tailnet policy file.

A tag can also have an empty list of owners in the tailnet policy file. All tags are implicitly owned by [Owners, Admins, and Network admins](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) of a tailnet. You can apply these tags to devices from the admin console and as part of an [auth key][docs-auth-keys].

The following example shows the tag:infrastructure with no tag owners.

```json
{
  "tagOwners": {
    "tag:server": ["dave@tailscale.com"],
    "tag:infrastructure": [], // No tag owners defined
  }
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

## Apply a tag to a device

You can tag devices using the admin console, the [Tailscale CLI][docs-cli], or the Tailscale API.

> Note:
>
> When you re-authenticate and tag a device, it generates a new [node key][docs-node-keys] for the device. The [Tailscale IP address][docs-100.x-addresses] for the device does not change.

#### Apply a tag to a device in the admin console

You must be an [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) of a tailnet to tag a device from the [admin console](https://console.tailscale.com/admin). You don't need to re-authenticate because the current user is automatically used to authenticate the device.

To tag a device from the admin console:

1. Open the [Machines](https://console.tailscale.com/admin/machines) page in the admin console.
2. Find the row corresponding to the device you are interested in.
3. Select on the  menu at the far right, then select the Edit tags option.
4. Add, change, or remove desired tags. To apply a tag, it must already exist in the [tailnet policy file][docs-tailnet-policy-file].
5. Select Save to apply tags.

[Owners, Admins, and Network admins](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) can apply any tag from the admin console even if they don't own the tag.

> Note:
>
> You cannot remove all tags from a tagged device in the admin console because the device must have an identity. Either assign the device a new tag or re-authenticate to Tailscale from the device.

#### Apply a tag to a device with the CLI

You can use the [Tailscale CLI][docs-cli] to add and remove tags from devices running Linux, macOS, or Windows. To tag other devices, use the admin console.

To assign tags to a device using the CLI, run tailscale login command with the --advertise-tags=tag:<tag-name> flag.

```shell
sudo tailscale login --advertise-tags=tag:server
```

To assign multiple tags to a device, pass multiple tags (separated with commas) to the --advertise-tags flag.

```shell
sudo tailscale login --advertise-tags=tag:server,tag:development
```
