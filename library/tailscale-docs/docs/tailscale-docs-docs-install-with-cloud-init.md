---
title: "Install Tailscale with cloud-init"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/install/with-cloud-init.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Install Tailscale with cloud-init."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-install-with-cloud-init-2.md
---

# Install Tailscale with cloud-init

> Source: https://tailscale.com/docs/install/with-cloud-init.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Install Tailscale with cloud-init.

Last validated Jan 5, 2026

Cloud-init is a standard mechanism for initializing new server images, typically with a cloud provider. The project was started by Canonical, and is now supported by [multiple operating systems and most major Linux distributions][xt-cloudinit-distros] and is available on [nearly all public cloud providers][xt-cloudinit-datasources-supported].

> Note:
>
> The following related video provides additional context and examples.

[How to use cloud-init and Tailscale part 1 | Automate your cloud infrastructure as code! (video)](https://www.youtube.com/watch?v=e-X5FJwrkaA)

This document only touches on a subset of cloud-init's capabilities. In particular, it provides a template to direct a new machine to automatically join a tailnet on first boot with a "cloud-config" file. This kind of file is used in the user data portion of the cloud-init process. The specifics of how to provide this file vary between cloud providers; we've provided some links in the [vendor-specific documentation][ar-vendor-specific-cloud-init-documentation] section.

Because of cloud-init's connection to providers of major cloud infrastructure, it's typically associated with use cases involving the automated instantiation of many machines. Indeed, this document may be of assistance to users who are spinning up many nodes and want them each to join a tailnet without manual configuration.

This cloud-init configuration may also be helpful for users who are only creating a small number of nodes, and want to be able to interact with those machines over Tailscale as soon as they are available. For example, a user may be creating a machine on a public VPS to provide an exit node or a service available over the tailnet. Using cloud-init can make the machine accessible over Tailscale immediately, without having to first set up SSH and log in to do initial configuration.

## Install Tailscale with cloud-init (continued 1)

> Note:
>
> We've developed a [utility called Tailgraft][xt-gh-tailscale-tailgraft] to automate the use of cloud configuration files on Raspberry Pi machines. Read more in the
> [blog post announcing the tool][xt-tailgraft].

All the Tailscale installation and configuration occurs in a block called runcmd that specifies commands to run toward the end of the first boot process. If you've already got a cloud-config file, you can add this block to the end of it, or it can serve as the entire file.

As indicated in the template, this usage requires an [auth key][docs-auth-keys]. You can generate an auth key from the [Keys](https://console.tailscale.com/admin/settings/keys) page of the admin console, or through an authenticated instance of the [get-authkey utility][docs-oauth-clients-get-authkey-utility].

## A cloud-config sample template

```
#cloud-config
# The above header must generally appear on the first line of a cloud config
# file, but all other lines that begin with a # are optional comments.

runcmd:
  # One-command install, from https://tailscale.com/download/
  - ['sh', '-c', 'curl -fsSL https://tailscale.com/install.sh | sh']
  # Set sysctl settings for IP forwarding (useful when configuring an exit node)
  - ['sh', '-c', "echo 'net.ipv4.ip_forward = 1' | sudo tee -a /etc/sysctl.d/99-tailscale.conf && echo 'net.ipv6.conf.all.forwarding = 1' | sudo tee -a /etc/sysctl.d/99-tailscale.conf && sudo sysctl -p /etc/sysctl.d/99-tailscale.conf" ]
  # Generate an auth key from your Admin console
  # https://console.tailscale.com/admin/settings/keys
  # and replace the placeholder below
  - ['tailscale', 'up', '--auth-key=tskey-abcdef1432341818']
  # (Optional) Include this line to make this node available over Tailscale SSH
  - ['tailscale', 'set', '--ssh']
  # (Optional) Include this line to configure this machine as an exit node
  - ['tailscale', 'set', '--advertise-exit-node']
```
