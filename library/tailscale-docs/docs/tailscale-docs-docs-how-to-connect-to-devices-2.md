---
title: "Connect to devices: Access control"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/how-to/connect-to-devices.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect to devices: Access control."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-connect-to-devices.md
---

# Connect to devices

> Source: https://tailscale.com/docs/how-to/connect-to-devices.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect to devices: Access control.

## Access control

When you create a tailnet, Tailscale automatically applies a [default access control policy][docs-default-acl] that lets you connect to all devices you own. You can customize [access control policies][docs-access-control] (such as [ACLs][docs-acls] or [grants][docs-grants]) in the [tailnet policy file][docs-edit-policies] to create policies that control how devices in your tailnet connect to each other and other devices on the internet.

## Tailscale SSH

Tailscale offers a built-in SSH feature that extends and simplifies SSH connections between your devices. When enabled, [Tailscale SSH][docs-tailscale-ssh] manages the authentication and authorization of SSH connections in your tailnet, letting you add additional security checks and providing a web console interface.

## Sharing devices

You can [share devices][docs-sharing] or [specific services][docs-tailscale-serve] with other Tailscale users, allowing collaboration while maintaining security.

## Routing

You can configure a device to route outbound traffic by running it as an [exit node][docs-exit-nodes] or inbound traffic by running it as a [subnet router][docs-subnets]. Using a device as a subnet router lets you access devices without installing the Tailscale client.

[ar-connect-to-service]: #connect-to-a-service

[ar-ensure-services-are-running]: #ensure-services-are-running

[ar-identify-devices]: #identify-your-devices

[docs-access-control]: /docs/features/access-control

[docs-edit-policies]: /docs/features/tailnet-policy-file/manage-tailnet-policies

[docs-acls]: /docs/features/access-control/acls

[docs-cloud-server]: /docs/cloud-server

[docs-database]: /docs/database

[docs-default-acl]: /docs/reference/examples/acls#allow-all-default-acl

[docs-device-connectivity]: /docs/reference/device-connectivity

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-firewalls]: /docs/integrations/firewalls

[docs-grants]: /docs/features/access-control/grants

[docs-machine-name]: /docs/concepts/machine-names

[docs-magicdns]: /docs/features/magicdns

[docs-nas]: /docs/integrations/nas

[docs-remote-code]: /docs/remote-code

[docs-secure-rdp-windows]: /docs/solutions/access-remote-desktops-using-windows-rdp

[docs-services]: /docs/features/services

[docs-sharing]: /docs/features/sharing

[docs-subnets]: /docs/features/subnet-routers

[docs-tailscale-ip-addresses]: /docs/concepts/tailscale-ip-addresses

[docs-tailscale-ping]: /docs/reference/tailscale-cli#ping

[docs-tailscale-serve]: /docs/features/tailscale-serve

[docs-tailscale-ssh]: /docs/features/tailscale-ssh
