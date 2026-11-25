---
title: "Tailscale identity: Embed Tailscale into a Go program"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailscale-identity.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale identity: Embed Tailscale into a Go program."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-identity.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-identity-3.md
---

# Tailscale identity

> Source: https://tailscale.com/docs/concepts/tailscale-identity.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale identity: Embed Tailscale into a Go program.

## Embed Tailscale into a Go program

[tsnet][docs-tsnet] is a library that lets you embed Tailscale inside a Go program. With tsnet, you can programmatically make direct connections to devices in your tailnet, just like any other device in your tailnet would. A significant advantage of tsnet is that it lets you have multiple applications, each registered as their own node, running at the same time and on the same device. Each tsnet application is its own Tailscale node, complete with its own IP address, access control rules, and even user identity.

## Device ownership and authentication

Device ownership and authentication differ between user and non-user devices.

## User devices

When a Tailscale user logs in to a new device (that is, a device not previously joined to a tailnet), an identity provider authenticates the user, including using any multifactor authentication settings configured for the IdP. Tailscale itself is not an identity provider and instead integrates with any IdP that is compliant with the OIDC spec.

Once logged in, the authenticated identity is part of any Tailscale connection for the user. The user "owns" the device from a tailnet perspective. If the user is removed from the tailnet, so are all devices that they own.

## Tagged devices

For devices that shouldn't be owned by a user (such as a server, an IoT device, a process running in a Docker container, and others), Tailscale provides [tags][docs-tags]. Tags let you attach identity to non-user devices and also let you manage access control policies based on purpose. For example, you could apply the tag:webserver tag to a server that serves as a web server, and also apply the tag:internal-access tag to the same server if it is used only for internal access.

An [authentication key][docs-auth-keys] (auth key) is how Tailscale can authenticate a non-user device (as well as a user device) without requiring an interactive login. Individual users or an [OAuth client][docs-oauth-client] can create an auth key. An auth key authenticates a device to the specific tailnet in which the auth key was generated.

The owner of a device authenticated by an auth key is either the user that created the auth key, or one or more tags that the user specified when creating the auth key. Tagging a device results in the user previously associated with the device no longer owning the device. The identity used for any Tailscale connection by a tagged device is the set of tags assigned to the device.

An authenticated user or tagged device is a necessary component of a node.
