---
title: "Group devices with tags: Use cases"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tags.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Group devices with tags: Use cases."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags-3.md
---

# Group devices with tags

> Source: https://tailscale.com/docs/features/tags.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Group devices with tags: Use cases.

## Use cases

Tags are ideal for managing devices you don't want to link to a specific user (such as a server hosting a web application) because removing a user also removes all their devices. If you link a service-providing device to a user, you lose that device if you remove the user. Removing a user won't affect the device if you use tags to manage the device instead. Do not use tags to associate a user device with a user account. Tags are not designed to tie individual users to a device. They're intended to manage devices with service account roles. Using tags as a substitute for users poses a security risk because the user's devices will remain on your network even if you remove the user.

Tags provide a way to allow multiple users to manage a device. When you manage devices with users, you must link each device to a single user, which isn't ideal for devices that host shared resources. However, when you manage devices with tags, you can assign one or more users as tag owners with tags. These users can manage all the devices with the tags they own.

> Warning:
>
> Warnings about tags
>
> Only use tags for non-human machines. Users can only access and use Tailscale through their designated user accounts. Using tags to annotate user devices is poor practice because a device cannot simultaneously have a user and a tag. Adding a tag to a device removes the associated user. Devices can have tags or a user account, not both.
>
> Use tags to:
>
> * Manage devices you don't have tied to a specific user (such as a server hosting a web application).
> * Manage devices you want to allow multiple users to manage.
>
> Do not use tags to:
>
> * Annotate user devices.
> * Link a user device with a user.
> * Authenticate end-user devices, such as laptops or mobile devices.

## Ownership

There's no "tag" section of the tailnet policy file. Instead, you define tags by their owners in the tagOwners section of the tailnet policy file. Only owners of a tag can apply that tag to devices in your Tailscale network (known as a tailnet). Tag owners can be users, groups, or even other tags, which means you can create complex tag [ownership hierarchies][ar-ownership-hierarchies].

A tagged device's identity is the combination of all its tags (not the intersection). You can assign any number of tags to a device and manage the permissions for each tag separately. For example, if you have a device with the tags tag:postgresql, tag:prod, and tag:ci-cd, an access control policy for any one of these tags would apply to the device.

[Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) can apply any tag, even if they aren't tag owners.

## Tag vs. user authentication

Tags are parallel to user authentication. They serve the same role as a user account, except they're intended for service-based devices, such as a web server or an app connector. As a result, it's impossible for a user account identity and a tag identity to exist on the same device. Applying a tag to a device previously authenticated with a user account removes the user account. Similarly, authenticating a device with a user account removes all tags from the device.

Because tags are for non-user devices, they have qualities and limitations that make them unsuitable for authenticating end-user devices, such as a MacBook or a mobile device. For example, devices with a tag-based identity cannot use SSH to connect to a device with a user-based identity.

## Key expiry

When you apply a tag to a device for the first time and authenticate it, the tagged device's key expiry is disabled by default.

> Note:
>
> If you re-authenticate a device tagged before March 10, 2022, its expiry will be disabled by default.

If you change the tags on the device from the admin console, [Tailscale CLI][docs-cli], or the [Tailscale API][docs-api], the device's key expiry will not change unless you re-authenticate. After you re-authenticate, Tailscale disables the device's key expiry.

You can enable or disable key expiry on a device from the [Machines](https://console.tailscale.com/admin/machines) page of the admin console or by using the Tailscale API.
