---
title: "Tailscale CLI: drive"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscale-cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale CLI: drive."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-5.md
---

# Tailscale CLI

> Source: https://tailscale.com/docs/reference/tailscale-cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale CLI: drive.

## drive

Share a directory with your tailnet using [Taildrive][docs-taildrive].

```shell
tailscale drive share <name> <path>
tailscale drive rename <oldname> <newname>
tailscale drive unshare <name>
tailscale drive list
```

Subcommands:

* share Create or modify a share.
* rename Rename a share.
* unshare Remove a share.
* list List current shares.

## completion

Configure tab-completion for the Tailscale CLI.

```shell
tailscale completion <subcommand> [flags]
```

Subcommands:

* bash Configure tab-completion for the bash shell.
* zsh Configure tab-completion for the zsh shell.
* fish Configure tab-completion for the fish shell.
* powershell Configure tab-completion for PowerShell.

Available flags:

* --flags=<true|false> Configure whether to suggest flags (in addition to subcommands). Set to true by default.
* --descs=<true|false> Configure whether to include descriptions of subcommands in the suggestions. Set to true by default.

## configure

Configure resources that you want to include in your tailnet.

```shell
tailscale configure <subcommands>
```

Subcommands:

* kubeconfig (alpha) Configure kubectl to connect to a Kubernetes cluster using Tailscale.
* mac-vpn Install or uninstall the VPN configuration on [App Store][docs-macos-mac-app-store] and [Standalone variant][docs-macos-standalone] of macOS.
* synology Configure Synology to enable outbound connections needed for Tailscale.
* sysext Activate, deactivate, or manage the state of the Tailscale [system extension][docs-apple-sysext] on the [Standalone variant][docs-macos-standalone] of macOS.
* systray Manage the systray client for Linux.

Available flags for kubeconfig:

* --http Use HTTP instead of HTTPS to connect to the auth proxy. Ignored if you include a scheme in the hostname argument.

Available subcommands for mac-vpn:

* install Write the Tailscale VPN configuration to the macOS settings.
* uninstall Delete the Tailscale VPN configuration from the macOS settings.

Available subcommands for sysext:

* activate Register the Tailscale system extension with macOS.
* deactivate Deactivate the Tailscale system extension on macOS.
* status Print the enablement status of the Tailscale system extension.

Available flags for systray:

* --enable-startup=<init-system> Install the startup script for the init system. The only currently supported value is systemd.

Examples:

* To configure your local kubeconfig file for authentication with a Kubernetes auth proxy:

```shell
tailscale configure kubeconfig <hostname-or-fqdn>
```

* To configure Synology to enable outbound connections:

```shell
tailscale configure synology
```

## exit-node

Get information about [exit-nodes][docs-exit-nodes] in your tailnet.

```shell
tailscale exit-node <subcommands>
```

Available subcommands:

* list Lists the exit nodes in your tailnet.
* suggest Suggests a [recommended exit node][docs-auto-exit-nodes].

Available flags for list:

* --filter=<country> Filter exit nodes by country.

## file

Access and make files available to [Taildrop][docs-taildrop].

```shell
tailscale file cp <files...> <target>:
tailscale file get <target-directory>
```

Available commands:

* cp Copy files to a host.
* get Move files out of the Tailscale file inbox.

Available flags for cp:

* --name=<name> Alternate filename to use, especially useful when <file> is - (stdin).
* --targets List possible file cp targets.
* --update-interval=<time> How often to repaint the progress line; zero or negative disables progress display entirely. Defaults to 250ms.
* --verbose Verbose output.

Available flags for get:

* --conflict=<behavior> behavior when a conflicting (same-named) file already exists in the target directory.
  * skip Skip conflicting files: leave them in the Taildrop inbox and print an error. Get any non-conflicting files.
  * overwrite Overwrite existing file.
  * rename Write to a new number-suffixed filename.
* --loop Run get in a loop, receiving files as they come in.
* --verbose Verbose output.
* --wait Wait for a file to arrive if inbox is empty.
