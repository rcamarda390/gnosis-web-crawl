---
title: "Group devices with tags"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tags.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Group devices with tags."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags-2.md
---

# Group devices with tags

> Source: https://tailscale.com/docs/features/tags.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Group devices with tags.

Last validated Dec 4, 2025

> Note: Tags are available for [all plans](https://tailscale.com/pricing).

> Note:
>
> All plans include 50 tagged devices. You can purchase more tagged resources from the [Billing](https://console.tailscale.com/admin/settings/billing) page of the admin console, or through our [Sales team][co-contact-sales].

Tailscale tags are how you authenticate and identify non-user devices, such as servers and [ephemeral nodes][docs-ephemeral-nodes]. They serve two primary purposes: to provide an identity to non-user devices and to let you manage [access control policies][docs-access-control] based on *purpose*. In this context, a purpose could be anything from hosting a web server to serving as a [subnet router][docs-subnets] for employees in a specific geographic location.

Tags are essentially service accounts, but with more flexibility⎯you can assign multiple tags to a device to account for multiple purposes. For example, you might have a device that runs a PostgreSQL database and serves as a web server for internal access. In such a scenario, you could assign the device the following tags (each of which you could target individually using access control policies): tag:postgresql, tag:internal-access, and tag:web-server.

Other key characteristics of tags include:

* Applying a tag to a device removes any user-based authentication.
* Each non-user device can have as many tags as you need.
* Tags are defined in the tailnet policy file in the tagOwners section.
* Only designated tag owners can apply tags to devices; each tag can have as many owners as necessary.

## Requirements

Tags are a free feature and are available for all pricing plans. However, you must have permission to perform some tag-related operations:

* You must be an [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) of a tailnet to define a tag in the tailnet policy file.
* You must be a tag owner to assign a tag to a device. [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) can apply any tag, even if they don't own the tag.

## Limitations

Tags have the following limitations and restrictions:

* You cannot remove all tags from a device. A device with a tag-based identity must have at least one tag.
* You cannot remove tags using the --advertise-tags flag if the device uses an auth key. Instead, generate a new auth key with the latest set of tags.
* [IP sets][docs-ipsets] do not support tags.
* Devices with a tag-based identity can only SSH into other tagged devices; they cannot SSH into devices with a user-based identity.
* Some restrictions exist around using tags to define a group or as the SSH source.
