---
title: "Tailscale SSH: How is Tailscale SSH different? (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-ssh.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale SSH: How is Tailscale SSH different? (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh-3.md
---

# Tailscale SSH

> Source: https://tailscale.com/docs/features/tailscale-ssh.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale SSH: How is Tailscale SSH different? (cont. 1).

## How is Tailscale SSH different? (cont. 1)

|                           | SSH                                         | Tailscale SSH                                                                                  |
| ------------------------- | ------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| IP addresses              | Works with IP addresses.                    | Works with IP addresses.                                                                       |
| [MagicDNS][docs-magicdns] | Works with MagicDNS names.                  | Works with MagicDNS names.                                                                     |
| DNS Limitations           | Does not require DNS if using IP addresses. | Uses a custom known_hosts file with hostnames. If DNS cannot resolve, this can cause errors. |
| Access Controls           | Works with Access Controls.                 | Uses centralized policy management based on Tailscale identities.                              |
| SSH recording             |                                             | Works with SSH recording.                                                                      |
| macOS                     | Available.                                  | Requires use of [open source tailscaled variant][docs-macos-variants-open-source].           |

For additional information, refer to [Limitations][ar-limitations].

## How does it work?

Compared to using SSH keys, using Tailscale SSH changes how authentication of your connections, key generation and distribution, and user revocation work.

## Authentication and authorization

Normally, to establish an SSH connection, the local SSH client you use will connect to the SSH server on the machine you're trying to reach.

With Tailscale SSH, Tailscale will authenticate and encrypt the connection over WireGuard, using Tailscale node keys. The SSH client and server will still create an SSH connection, but during the SSH protocol's authentication phase, the Tailscale SSH server already knows who the remote party is and takes over, not requiring the SSH client to provide further proof (using the SSH authentication type none).

Tailscale will only authorize the two devices to connect if the access control policies in the tailnet permit it. Tailscale uses netstack port interception and just-in-time automatic configuration of the client known_hosts file to make ssh myhost work without any new binary or configuration file. Tailscale implements the SSH File Transfer Protocol (SFTP) which lets SCP and SFTP work for newer SSH clients.

## Encryption

With Tailscale SSH, in addition to encryption provided by the SSH protocol, Tailscale encrypts the connection end-to-end using WireGuard, which also includes integrity.

## Key management and distribution

Tailscale already manages and distributes [node keys and machine keys][bl-tailscale-key-management] for devices in your tailnet. Tailscale uses the node key for authentication, authorization, and encryption of the SSH connection.

With Tailscale SSH, Tailscale also distributes public SSH host keys. The private key is stored locally, and the public key is shared with the Tailscale control plane for distribution. This host key means that the SSH client recognizes the host it is connecting to. Once the host is recognized, Tailscale stores the host key to avoid presenting the user with an "unknown host" error message.

Based on an [access control policy][docs-access-control], if two devices are permitted to connect, then Tailscale's control plane will share their public node keys for discovery, which lets these devices generate an end-to-end encrypted WireGuard connection. If also permitted by the access control policy, Tailscale will share their public SSH host keys, which lets these devices be recognized as part of an SSH connection. If a key is compromised, the user can [remove the keys on the device, re-install Tailscale][docs-uninstall], and re-authenticate to generate and distribute new node and SSH host keys.
