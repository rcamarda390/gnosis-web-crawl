---
title: "Protect your SSH servers using Tailscale"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/ssh-over-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Protect your SSH servers using Tailscale."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-ssh-over-tailscale-2.md
---

# Protect your SSH servers using Tailscale

> Source: https://tailscale.com/docs/reference/ssh-over-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Protect your SSH servers using Tailscale.

Last validated Jan 12, 2026

## What is Secure Shell (SSH)?

The secure shell protocol, or SSH, has been around now for over 25 years. It was designed to securely connect to a
server for remote access, directly running commands, or file transfers (using the scp or sftp applications). SSH is a
replacement for telnet, rlogin, rcp, rsh and ftp, which were used to perform similar tasks. Those protocols
are rarely used today even though some of them eventually added extensions for encryption. There are several open source
SSH clients available today for virtually every operating system.

Today, it's well known that unprotected data transfers over the public internet or open Wi-Fi networks are dangerous;
transmissions can be intercepted or modified. The SSH protocol is a useful tool for addressing this problem by creating
a secure remote access connection using encryption, but comes with some caveats.

## Why use SSH?

If you need to remotely access a server or transfer files, SSH encrypts what you need to send over a public network.
It's based on a rigorously tested protocol, while being highly user-friendly and configurable.

## What can SSH do?

An SSH client is a local application that is used to connect to a remote computer, typically for secure logins as well
as secure file transfers. This functionality is provided by the secure shell protocol, which is a cryptographic network
protocol.

SSH also has VPN-like capabilities built into it: SSH supports port forwarding (the client can ask the remote SSH server
to forward an outgoing connection), reverse port forwarding (the client can request that the remote SSH server forward
an incoming connection), dynamic port forwarding (the client creates port forwarding connections on-demand using the
SOCKS protocol) and tunnel device forwarding (the client and server can relay packets to each other, which when combined
with additional configuration can act as a VPN).

SSH has some less frequently used features that are sometimes disabled as they can be security concerns: it can forward
X11 connections (showing remote graphical applications on your client machine) and forward its authentication agent
(which permits connecting to other SSH servers using the saved credentials from your client machine).

All the SSH features can be used simultaneously, enabling the use of multiple sessions over one connection. If a new
session is desired (and the SSH client supports that feature), then it can attach to an existing connection without
needing to re-authenticate, which can be very convenient.

## How can I use SSH clients securely?

To use SSH securely, users first need to verify the host key of the server they're trying to reach. If the host key is
not checked, there is no proof that the user is connecting to the server that they expected. The SSH server then needs
to verify either the user's password or authentication key. If the SSH server only accepts connections from a private
network (either because the server is behind a NAT router or to improve security), the user also needs to connect
through another server connected to both the public internet and the private network, usually known as an SSH bastion but
sometimes called an SSH jump host, or SSH jump box.

Used alone, following SSH best practices can be difficult: host keys are often left unchecked, user keys and passwords
are rarely rotated, and connecting through an SSH bastion can be inconvenient. Tailscale can help mitigate the first two
issues and avoid the last issue entirely.
