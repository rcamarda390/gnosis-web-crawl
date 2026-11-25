---
title: "Tailscale SSH"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-ssh.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale SSH."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh-2.md
---

# Tailscale SSH

> Source: https://tailscale.com/docs/features/tailscale-ssh.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale SSH.

Last validated Jan 5, 2026

Tailscale SSH lets Tailscale manage the authentication and authorization of SSH connections in your tailnet.

> Note: Tailscale SSH is available for [all plans](https://tailscale.com/pricing).

> Note:
>
> The following related video provides additional context and examples.

[What is Tailscale SSH? (video)](https://www.youtube.com/watch?v=08clF9srJ2k)

## Why it matters

With Tailscale SSH, you can:

* SSH as normal, using Tailscale for authentication. With Tailscale SSH, Tailscale takes over port 22 for SSH connections incoming from the Tailscale network. Tailscale will authenticate and encrypt the connection over WireGuard, using Tailscale node keys. The SSH client and server will still create an encrypted SSH connection, but it will not be further authenticated.
* Verify high-risk connections with check mode. Optionally require certain connections, or connections as certain users (for example, root), to re-authenticate before connecting. This lets the user access these high-risk applications for the next 12 hours or for a specified check period before re-authenticating again.

Your SSH configuration (/etc/ssh/sshd_config) and keys (~/.ssh/authorized_keys) files will not be modified, which means that other SSH connections to the same host, not made over Tailscale, will still work.

## Benefits

* Reduce management of SSH keys—Tailscale SSH uses WireGuard keys that are automatically generated and expire after a session ends.
* Enforce access by leveraging Tailscale access controls—give access only to users and groups that need SSH and enforce it with check mode.
* Record SSH sessions with SSH recording—enforce [SSH recording][docs-ssh-recording] for audit, troubleshooting, and compliance requirements.

## Use cases

* SSH access to infrastructure—ensure all SSH traffic is routed over the tailnet.
* Reduce usage of other tools—consolidate tooling for managing SSH access.
* Meet compliance needs—meet workforce regulatory and compliance requirements for SSH.

## How is Tailscale SSH different?

Historically, to secure an SSH connection, you generate a key pair on the machine you are connecting from (known as the client), with the private key stored on the client, and the public key distributed to the device you want to connect to (known as the server). This lets the server authenticate communication from the client.

With Tailscale, you can already connect machines in your network, and encrypt communications end-to-end from one point to another—and this includes, for example, SSH-ing from your work laptop to your work desktop. Tailscale also knows your identity, since that's how you connected to your tailnet. When you enable Tailscale SSH, Tailscale claims port 22 for the Tailscale IP address (that is, only for traffic coming from your tailnet) on the devices for which you have enabled Tailscale SSH. This routes SSH traffic for the device from the Tailscale network to an SSH server run by Tailscale, instead of your standard SSH server. With Tailscale SSH, based on the access control policies in your tailnet, you can allow devices to connect over SSH and rely on Tailscale instead of public keys for authentication.
