---
title: "Set up servers"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/servers.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Set up servers."
relates_to:
---

# Set up servers

> Source: https://tailscale.com/docs/servers.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Set up servers.

Last validated Mar 3, 2025

A server in Tailscale is a device that provides resources or services to other devices in your Tailscale network (known as a tailnet). Unlike user devices which authenticate through your identity provider, servers are typically non-human devices that require different authentication methods, such as tags and auth keys. Servers can be physical machines, virtual machines, or cloud instances that run services like web applications, databases, or file shares.

## Authenticate devices and verify identity

Unlike user devices, which authenticate through identity providers, servers need a different approach. Tailscale provides tags for server identity management and auth keys for automated authentication.

[Setting up a server on your Tailscale network](by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-set-up-servers.md) — Set up a server in your tailnet, and use Tailscale SSH to manage authentication for those servers.

[Group devices with tags](by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags.md) — Use Tailscale tags to authenticate and identify non-user devices, such as a server.

[Auth keys](https://tailscale.com/docs/features/access-control/auth-keys) — Use Tailscale auth keys to authenticate devices, automate device provisioning, and enhance security. Create and manage auth keys for streamlined network access and control.

[Ephemeral nodes](by-subject/tailscale-docs/docs/tailscale-docs-docs-features-ephemeral-nodes.md) — Use ephemeral nodes in Tailscale for managing short-lived devices like containers and CI/CD systems.

## Secure remote access and enable TLS connections

After you authenticate your servers, you need secure ways to access and manage them. Tailscale provides built-in support for both SSH and HTTPS access.

Tailscale SSH eliminates the complexity of traditional SSH key management. It automatically handles key distribution and user authentication based on your existing identity provider permissions.

[Tailscale SSH](by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh.md) — Use Tailscale SSH to manage the authentication and authorization of SSH connections in your tailnet.

Tailscale secures connections between tailnet devices with end-to-end encryption. However, some applications are not aware of that and might warn users or disable features based on the fact that HTTP URLs to your tailnet services look unencrypted because they're not using TLS certificates. You can prevent these problems by configuring your tailnet to use HTTPS.

[Enabling HTTPS](by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-set-up-https-certificates.md) — Configure HTTPS for devices in your Tailscale network.
