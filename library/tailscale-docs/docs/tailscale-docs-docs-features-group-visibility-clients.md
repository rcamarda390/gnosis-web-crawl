---
title: "Group visibility on Tailscale clients"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/group-visibility-clients.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Group visibility on Tailscale clients."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-group-visibility-clients-2.md
---

# Group visibility on Tailscale clients

> Source: https://tailscale.com/docs/features/group-visibility-clients.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Group visibility on Tailscale clients.

Last validated Jun 10, 2026

You can configure devices on your Tailscale network (known as a tailnet) to receive group membership information from the Tailscale [control plane][docs-control-data-planes-control-plane]. The group information includes both [groups][docs-policy-file-groups] defined in the tailnet policy file and [groups synchronized][docs-user-group-provisioning] from identity providers by using System for Cross-domain Identity Management (SCIM). Once a Tailscale client has been configured to receive group information, that information is available by using the [Tailscale CLI][docs-tailscale-cli], the [tsnet][docs-tsnet] library, and [LocalAPI][xt-go-tailscale-ipn-localapi].

> Note: This feature is currently in alpha.

## Requirements

Before you can receive group information in clients, ensure you meet these requirements.

* You can edit your tailnet policy file. You need to be an [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) to edit a tailnet policy file.
* The devices that you want to receive group membership information are running Tailscale v1.97.8 or later.
* (Optional) You can assign a [tag][docs-tags] to devices that need to receive group membership information.

## Use cases

* Group-specific functionality

  Applications can use group membership information to enable or disable features without requiring additional user authorization. For example, you can turn on additional features if a user is in a group for beta testers or in a group for a paid plan.

* Visibility into group usage

  Applications can log group membership as part of their logs and audit trails. This might be useful for adoption analysis, cost tracking, and incident investigation.

## How it works

Some applications need information based on [Tailscale identity][docs-tailscale-identity] for the connecting user so the application can communicate that information to a user interface (UI) or its own clients. To support this, the Tailscale control plane sends each device the following information if the user has access to the device:

* user name
* user login
* user profile picture URL

By default, the Tailscale control plane does not send group membership information to devices. To enable this, use the node-attr-visible-groups [node attribute][docs-policy-file-node-attributes] as an application capability, apply it to a set of devices, and specify which groups those devices have access to.

An application running on a device that contains the node-attr-visible-groups attribute can then retrieve the group membership information from the device by using the [tsnet][docs-tsnet] library or [LocalAPI][xt-go-tailscale-ipn-localapi].

## Update your tailnet policy file

Configure your [tailnet policy file][docs-tailnet-policy-file] to update the Tailscale control plane with which devices can receive group information. You need to make the following updates to your tailnet policy file:

* (Optional) Create a tag to identify which devices will have the capability to receive group membership information.
* Create a node attribute to identify which groups will be visible to the devices.

You need to be an [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) to edit a tailnet policy file.

## (Optional) Create a tag

Create a tag so that you can apply the tag to the devices for which you want to receive group information. For purposes of this example, name the tag prod.

1. Go to the [Access controls](https://console.tailscale.com/admin/acls/file) page of the admin console.

2. If you don't already have a tagOwners field in your tailnet policy file, create it.

   ```json {2-4}
   {
     "tagOwners": {

     },
   }
   ```

3. Within the tagOwners field, create a tag named prod and assign autogroup:admin as the tag owner.

   ```json {3}
   {
     "tagOwners": {
        "tag:prod": ["autogroup:admin"],
     },
   }
   ```

   This lets any admin of your tailnet assign the prod tag to devices.
