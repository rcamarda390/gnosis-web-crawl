---
title: "Tailscale CLI: funnel"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscale-cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale CLI: funnel."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-6.md
---

# Tailscale CLI

> Source: https://tailscale.com/docs/reference/tailscale-cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale CLI: funnel.

## funnel

Serve content and local servers from your Tailscale node to the internet.

To limit local service access to your tailnet, use the [serve][ar-serve] command.

```shell
tailscale funnel <target>
tailscale funnel <subcommand> [flags] <args>
```

Serving a file, a directory, or a Unix socket requires root. Forwarding a port does not. For details, refer to the [tailscale funnel][docs-tailscale-funnel] topic.

Subcommands:

* [status][docs-tailscale-funnel-get-the-status] Gets the status.
* [reset][docs-tailscale-funnel-reset-tailscale-funnel] Resets the configuration.

For more information, refer to the [tailscale funnel][docs-tailscale-funnel] topic.

## get

Get the current preferences for the machine.

This command shows the preferences that were configured by the [set][ar-set] or [up][ar-up] commands.

With no argument or all, all preferences are shown. With a specific setting name, only that value is shown.

The setting names are the same flag names accepted by [tailscale set][ar-set].

Note that when using [Fast User Switching][docs-fast-user-switching], only the preferences for the currently connected tailnet are shown.

```shell
tailscale get [flags] [setting-name | all]
```

Available flags:

* --json Output in JSON format.
* --set-flags Output in the form of command-line flags for the [set][ar-set] command. For example, this command sets every preference to its current value: tailscale set $(tailscale get --set-flags).

## ip

Get a device's Tailscale IP address.

```shell
tailscale ip [flags] [<hostname>]
```

By default, this command returns both an [100.x.y.z IPv4 address][docs-ip-and-dns-addresses] and an IPv6 address for the current device. You can return only an IPv4 or IPv6 address by passing either the -4 or -6 flags.

```shell
tailscale ip -4
```

For example, this command will return information similar to the following:

```shell
100.121.112.23
```

You can also find the Tailscale IP for other devices on your network by adding the device hostname after the command. For example:

```shell
tailscale ip raspberrypi
```

This command will return information similar to the following:

```shell
100.126.153.111
fd7a:115c:a1e0:ab12:4843:cd96:627e:9975
```

Available flags:

* --4 Only return an IPv4 address.
* --6 Only return an IPv6 address.
* --1 Only return one address, preferring IPv4.
* --assert=<specific-ip-address> Assert that the node's IP (or one of the node's IPs) matches this IP address.

## licenses

Get open source license information.

```shell
tailscale licenses
```

## lock

Manage [Tailnet Lock][docs-tailnet-lock] for your tailnet.

```shell
tailscale lock <subcommand> [flags] <args>
```

Common subcommands:

* [init][docs-tailscale-lock-lock-init] Initializes Tailnet Lock.
* [status][docs-tailscale-lock-lock-status] Outputs the state of Tailnet Lock.
* [add][docs-tailscale-lock-lock-add] Adds one or more trusted signing keys to Tailnet Lock.
* [remove][docs-tailscale-lock-lock-remove] Removes one or more trusted signing keys from Tailnet Lock.
* [sign][docs-tailscale-lock-lock-sign] Signs a node key and transmits the signature to the coordination server.

Running tailscale lock with no subcommand and no arguments is equivalent to running [tailscale lock status][docs-tailscale-lock-lock-status].

For a complete list of subcommands and flags, refer to the [tailscale lock][docs-tailscale-lock] topic.

## login

Log into Tailscale (and add this device to your Tailscale network). For more information about logging in, refer to [fast-user-switching][docs-fast-user-switching].

```shell
tailscale login [flags]
```

Available flags:
