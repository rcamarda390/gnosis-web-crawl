---
title: "Tailscale CLI: ssh"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscale-cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale CLI: ssh."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-9.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-11.md
---

# Tailscale CLI

> Source: https://tailscale.com/docs/reference/tailscale-cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale CLI: ssh.

## ssh

Establish a [Tailscale SSH][docs-tailscale-ssh] session to a Tailscale machine.

You can often use the regular ssh command or another SSH client to make an SSH session to a Tailscale machine. However, when your local node is in [userspace-networking][docs-kernel-vs-userspace-routers-netstack] mode and can't make a direct connection, use tailscale ssh. This sets up an SSH ProxyCommand to connect through the local tailscaled daemon. You can also use tailscale ssh when your local node is in [kernel][docs-kernel-vs-userspace-routers-kernel] mode.

The tailscale ssh command automatically checks the destination server's SSH host key against the node's SSH host key as advertised by using the Tailscale coordination server.

```shell
tailscale ssh <args>
```

<args> is one of the following forms:

* host The destination server. An interactive session will prompt you for the user name to use for the session.
* user@host The user name for the session and the destination server.

For both forms, host can be the destination server's [MagicDNS][docs-magicdns] name (even if --accept-dns=false was set on the local node) or the destination server's [Tailscale IP address][docs-ip-and-dns-addresses].

> Note:
>
> tailscale ssh is not available on sandboxed macOS builds—use the regular ssh client instead.

## status

Get the status of your connections to other Tailscale devices.

```shell
tailscale status
```

This command returns a condensed table of information in human-readable format:

```
1           2         3           4         5
100.1.2.3   device-a  apenwarr@   linux     active; direct <ip-port>, tx 1116 rx 1124
100.4.5.6   device-b  crawshaw@   macOS     active; relay <relay-server>, tx 1351 rx 4262
100.7.8.9   device-c  danderson@  windows   idle; tx 1214 rx 50
100.0.1.2   device-d  ross@       iOS       -
```

From left-to-right, these columns represent:

* Column 1 is a [Tailscale IP][docs-100.x-addresses], which you can use to connect to the device.
* Column 2 is the [machine name][docs-machine-names] of the device. If you use [MagicDNS][docs-magicdns], you can also use this name to connect.
* Column 3 is the email address for the owner of the device.
* Column 4 is the device OS.
* Column 5 shows the current connection status.

Connection status (column 5) is shown using three terms:

* active means traffic is currently being sent/received from this device. It also includes the connection type, which can be direct, relay, or peer-relay.
  * If the connection is direct, it includes peer device's IP address.
  * If the connection is relay, it includes the [DERP server][docs-derp-servers]'s city code (nyc, fra, tok, syd) for the respective location.
  * If the connection is [peer-relay][docs-peer-relays], it includes the Tailscale IP address of the peer relay and the VNI (virtual network interface) used.
* idle means traffic is not currently being sent/received from this device.
* - means no traffic has ever been sent/received from this device.

active and idle connection statuses will also include tx/rx values indicating the number of bytes sent (tx) and received (rx) from this device.

Running tailscale status with the --json flag returns a machine-readable JSON response.

```shell
tailscale status --json
```
