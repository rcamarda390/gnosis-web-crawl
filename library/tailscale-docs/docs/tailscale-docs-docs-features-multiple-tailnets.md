---
title: "Manage multiple tailnets"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/multiple-tailnets.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Manage multiple tailnets."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-multiple-tailnets-2.md
---

# Manage multiple tailnets

> Source: https://tailscale.com/docs/features/multiple-tailnets.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage multiple tailnets.

Last validated Feb 4, 2026

You can create multiple Tailscale networks (known as tailnets) under a single organization, using a common identity provider and domain.

> Note: Multiple tailnets are currently in alpha.

> Note:
>
> To create multiple tailnets for your organization, contact our [sales][co-contact-sales] team.

A single organization contains a tailnet for its domain, and can contain other tailnets.

An organization with multiple tailnets.

> Note:
>
> All additional tailnets must use the same domain and identity provider as your existing tailnet. At a future date, Tailscale will allow arbitrary combinations of identity providers and domains in your organization.

## Create additional tailnets

Currently, users are not able to create additional tailnets in a self-serve manner. Contact your Account Executive or Solutions Engineer to create an additional tailnet on your behalf. You will need to provide:

* The desired [display name][docs-display-name] for your additional tailnet. You can change this display name later.
  * Display names can be up to 65 characters and can contain letters, numbers, spaces, apostrophes, and hyphens. You may not use periods or underscores.
* The email address of the user who should be designated as the Owner of the additional tailnet. This must be an existing user in your current tailnet.
* Whether the tailnet should be listed for users that have not joined it.

## Access the admin console of additional tailnets

> Danger:
>
> All users in your organization will be able to join additional tailnets that are created. If you want to restrict who is able to join an additional tailnet, you must turn on [User approval][docs-user-approval] for that tailnet. At a future date, Tailscale will introduce granular access rules to determine which users are allowed to join additional tailnets.
>
> [docs-user-approval]: /docs/features/access-control/user-approval

### Select an additional tailnet during sign-in

An example of Tailscale's authentication flow that lets the user select from multiple tailnets that their user login can access. The tailnets listed are Example tailnet 1 and Example tailnet 2. The 'Join a tailnet' field contains a third tailnet, Example tailnet 3.

In this example, Amelie has access to three tailnets in total, but has only joined Example tailnet 1 and Example tailnet 2.

When signing in to Tailscale, if your organization has multiple tailnets, you're directed to a tailnet selector that lets you choose the tailnet you wish to sign in to.

Additional tailnets that you have not joined display at the bottom of this selector unless marked as unlisted.

### Switch to an additional tailnet from the admin console

The Tailscale admin console with the user menu underneath the user's profile picture expanded. Listing additional tailnets that the user can switch to. As well as an option to join additional tailnets.

To switch between admin consoles for your organization's tailnets, select your profile picture in the top right corner of the admin console, and choose the correct tailnet from the dropdown.

Only tailnets you have joined display. To join additional tailnets, select Join additional tailnets.

## Add devices to your additional tailnet

### Authenticate devices through your identity provider

When you create an additional tailnet for your organization, it will appear as an option during the authentication flow for devices. Select the tailnet to which you'd like to add the device.

### Authenticate devices with auth keys

The steps to add a device to an additional tailnet with an auth key have not changed. Sign into the tailnet's admin console or switch to that tailnet's console, and then follow the [standard steps for creating an auth key][docs-auth-keys].
