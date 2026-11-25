---
title: "Tailscale SSH: User revocation"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-ssh.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale SSH: User revocation."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh-4.md
---

# Tailscale SSH

> Source: https://tailscale.com/docs/features/tailscale-ssh.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale SSH: User revocation.

## User revocation

[Access control policies][docs-access-control] determine which devices, and which users, are authorized for an SSH connection. Unlike with SSH keys which need to be purged, to remove a user's ability to SSH to a device, the access control policy can be updated to restrict a user's access. Once the access control policy is saved, clients respond to the new rules within seconds. This will stop existing SSH connections the user has established.

## Check mode

Optionally, connections over Tailscale SSH can require a user to re-authenticate before establishing an SSH connection. This requires the user to sign in again with their identity provider. A user will not need to re-authenticate for other connections in check mode for the next 12 hours, or a specified check period.

## Prerequisites

Tailscale SSH's server component is only available on:

* Linux
* macOS open source [tailscale + tailscaled CLI devices][xt-gh-tailscale-tailscaled-macos]

You can connect from any device running Tailscale, regardless of platform. Tailscale SSH's server component requires Tailscale v1.24 or later.

To enable Tailscale SSH, you must:

* Advertise Tailscale SSH from the destination to which you want to connect.
* Ensure an access control policy exists that grants the source with access to the destination on port 22.
  * This is not necessary if you haven't modified the [access control policies][docs-access-control] in your account, as the [default access control policy][docs-acl-samples-all-default] grants access to all devices in the tailnet.
  * This may require modifying the tailnet policy file to include SSH. You need to be an [Admin or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) to modify the tailnet policy file.
* Ensure an access control policy exists that lets the source use SSH to connect to the destination machine using Tailscale SSH.
  * This is not necessary if you haven't modified the [access control policies][docs-access-control] in your account, as the [SSH access rules in the default access control policy][ar-ssh-acls-default] grant SSH access to all devices.
  * This will require modifying the tailnet policy file to include SSH policies. You need to be an [Admin or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) to modify the tailnet policy file.

## Advertise SSH on the host

On the host being connected to, you need to advertise that Tailscale is managing SSH connections which originate from the Tailscale network to this host. To do so, run:

```shell
tailscale set --ssh
```

> Warning:
>
> Running tailscale set --ssh will cause any existing SSH connections you have to the host's Tailscale IP to hang.

This generates a host key pair, shares its public half with the Tailscale control plane for distribution to clients, and configures tailscaled to intercept all traffic from your tailnet that is routed to port 22 on the Tailscale IP address. This SSH initialization only needs to be done once per host.
