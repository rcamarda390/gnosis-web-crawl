---
title: "macOS and iOS shortcuts"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/mac-ios-shortcuts.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use macOS and iOS shortcuts."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-mac-ios-shortcuts-2.md
---

# macOS and iOS shortcuts

> Source: https://tailscale.com/docs/features/mac-ios-shortcuts.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use macOS and iOS shortcuts.

Last validated Jan 5, 2026

Tailscale works with the Shortcuts app on macOS and iOS to provide several built-in shortcut actions, allowing you to automate tasks. For example, you can create shortcuts to connect your device to a tailnet, use an exit node, or switch user accounts.

You can combine the Tailscale actions with other available actions to customize tasks, such as automatically connecting to your tailnet if your device is not on your home Wi-Fi. Depending on how you set up your shortcuts, you access shortcuts in the Shortcuts app, the menu bar, in Spotlight, and other places.

> Note:
>
> For general information about macOS and iOS shortcuts, refer to Apple's [Shortcuts User Guide for Mac][xt-mac-shortcuts] and [Shortcuts User Guide for iOS][xt-ios-shortcuts].

## Prerequisites

To use Tailscale with the Shortcuts app, you must meet the following requirements:

* Tailscale version 1.36 or later
* macOS Monterey 12.0 or later
* iOS 15.0 or later

## Available actions

The Tailscale client offers actions for interacting with accounts, devices, exit nodes, and your tailnet.

## Accounts

The following Tailscale actions let you manage your Tailscale accounts:

* [Find Accounts][ar-find-accounts]
* [Switch Accounts][ar-switch-accounts]

#### Find Accounts

Retrieve accounts signed into the Tailscale client that match the provided criteria. You can filter accounts by Display Name or Login Name. You can also specify the sort by, sort order, and limit of the results.

#### Switch Accounts

[Switch Tailscale user accounts][docs-fast-user-switching]. You can optionally specify the account username to which to switch. If you don't specify an account username, the action will ask you to select one when it runs.

## Devices

The following Tailscale actions let you manage devices:

* [Find Devices][ar-find-devices]
* [Ping Devices][ar-ping-devices]
* [Send File][ar-send-files]

#### Find Devices

Retrieve all devices in your tailnet that match the provided criteria. You can filter devices by Name or connection status (Is Online or Is Offline). You can also specify the sort by, sort order, and limit of the results.

#### Ping Devices

Send a [ping][docs-tailscale-ping] to a device in your tailnet and retrieve the ping result. You can ping a device by its device name, [Tailscale IP address][docs-tailscale-ip-addresses], [MagicDNS][docs-magicdns] name, device ID, IPv4 address, or IPv6 address.

#### Send File

Use [Taildrop][docs-taildrop] to send one or more files to a device in your tailnet. You specify the files to send and the device to which to send the files.

## Exit nodes

> Note:
>
> You must already have an exit node in your tailnet before using it from a macOS or iOS shortcut.
>
> Exit node actions are sensitive actions because an exit node affects all network traffic on your device. On iOS, you must unlock your device before using an exit node action.

The following Tailscale actions let you manage [exit nodes][docs-exit-nodes]:

* [Use Exit Node][ar-use-exit-node]
* [Stop Using Exit Node][ar-stop-using-exit-node]

#### Use Exit Node

Set your device to use an exit node by its [name][docs-machine-names] or [Tailscale IP address][docs-tailscale-ip-addresses].

#### Stop Using Exit Node

Set your device to stop using an exit node.
