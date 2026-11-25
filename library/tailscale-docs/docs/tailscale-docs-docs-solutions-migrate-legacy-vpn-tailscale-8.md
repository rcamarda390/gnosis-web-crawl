---
title: "Migrate from a legacy VPN to Tailscale: Route public internet traffic through a single device"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/migrate-legacy-vpn-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Migrate from a legacy VPN to Tailscale: Route public internet traffic through a single device."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale-7.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale-9.md
---

# Migrate from a legacy VPN to Tailscale

> Source: https://tailscale.com/docs/solutions/migrate-legacy-vpn-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate from a legacy VPN to Tailscale: Route public internet traffic through a single device.

## Route public internet traffic through a single device

There might be times when you want Tailscale to route your public internet traffic. For example, you might want to route all your public internet traffic if:

* You're in a coffee shop with untrusted Wi-Fi.
* You're traveling overseas and need access to an online service (such as banking) only available in your home country.

You can route all your public internet traffic by setting a device on your network as an [exit node][docs-exit-nodes]. When you route all traffic through an exit node, you're effectively using default routes (0.0.0.0/0, ::/0), similar to how you would if you were using a typical virtual private network (VPN). For OS-specific instructions for setting up and using an exit node, refer to [Use exit nodes][docs-quick-guide-exit-nodes].

When you set up a device to serve as an exit node, you need to [allow the exit node from the admin console][docs-exit-nodes-allow-admin-console] unless you have set up [auto approvers][docs-acl-syntax-autoapprovers]. Use auto approvers so that when a device authenticated by a user that has access for the specified routes (as configured in the [autoApprovers][docs-acl-syntax-autoapprovers] section of your tailnet policy file), the device automatically has exit node approval.

## Control access to third-party and SaaS apps

[App connectors][docs-app-connectors] let you control access to third-party and software as a service (SaaS) applications available over your tailnet in the same way that you would for self-hosted applications. For information about using an app connector, refer to [App connectors][docs-app-connectors].

## Establish and record SSH sessions

[Tailscale SSH][docs-tailscale-ssh] lets Tailscale manage the authentication and authorization of SSH connections in your tailnet. With Tailscale SSH, you can SSH to a device as normal, and optionally verify high-risk connections with [check mode][docs-tailscale-ssh-check-mode].

[Tailscale SSH session recording][docs-ssh-session-recording] lets you stream logs of Tailscale SSH sessions to another device in your tailnet. These recordings use end-to-end encryption just like all other Tailscale traffic.

## Add and approve users and devices

There's several ways to add users to your tailnet. For details, refer to [Inviting users][docs-invite-users].

User approval is a feature that lets Tailscale network administrators review and approve new users before they can join your tailnet. When you enable user approval, the first time a new user logs in to a tailnet, the user's status needs approval. While in an unapproved state, the user can connect their device to the Tailscale coordination server, but cannot connect to other devices in the tailnet. An Owner, Admin, or IT admin of the tailnet can review the user information and set the user status to approved, or remove the user. For information about enabling user approval, refer to [Enable user approval for your network][docs-user-approval-enable].

Device approval is a feature that lets Tailscale network administrators review and approve new devices before they can join your tailnet. Use device approval to ensure only trusted devices, such as workplace-managed laptops and phones, can access a network. For information about enabling device approval, refer to [Enable device approval for your network][docs-device-approval-enable].

## Use auth keys to add new devices

You can use pre-authenticated keys ("auth keys") to register new devices without needing to sign in using a web browser. This applies whether or not you enable device approval. For details, refer to [Register a device with an auth key][docs-auth-keys-register].

## Enable HTTPS

Connections between Tailscale nodes use end-to-end encryption. Browsers, web APIs, and products like VS Code are not aware of that, however, and can warn users or disable features based on the fact that HTTP URLs to your tailnet services look unencrypted since they're not using Transport Layer Security (TLS) certificates. To provision TLS certificates for devices in your tailnet, refer to [Enabling HTTPS][docs-enabling-https].
