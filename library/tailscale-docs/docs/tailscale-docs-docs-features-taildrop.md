---
title: "Taildrop"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/taildrop.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Taildrop."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-taildrop-2.md
---

# Taildrop

> Source: https://tailscale.com/docs/features/taildrop.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Taildrop.

Last validated Jan 5, 2026

> Note: Taildrop is currently in alpha.

> Note: Taildrop is available for [all plans](https://tailscale.com/pricing).

Taildrop lets you send files between your personal devices on a Tailscale network (known as a tailnet).

Like all traffic sent over Tailscale, Taildrop transfers files over encrypted peer-to-peer connections, using the fastest available path. This makes it a great solution for sending sensitive or large files without third-party servers in the middle.

> Note:
>
> Taildrop is in public alpha, with many planned improvements to the user interface and capabilities. To try Taildrop, you must [opt-in for your network][ar-enable-taildrop-for-your-network].

## Enable Taildrop for your network

Because Taildrop is an alpha feature, you must opt-in your tailnet to the feature to use it. You can do so from the [General](https://console.tailscale.com/admin/settings/general) settings page of the admin console, by turning on the Send Files feature.

## Client setup

Except for network access storage (NAS) devices, Taildrop does not require client setup other than [installing Tailscale][docs-installation].

If you need to set up Taildrop for a NAS device, refer to [Taildrop with NAS devices][docs-taildrop-nas].

## Send files with Taildrop

You can transfer any kind of file with Taildrop.

Taildrop is currently limited to sending files between your own personal devices. You cannot send files to devices owned by other users (even users on the same Tailscale network).

> Note:
>
> Taildrop permits you to share files between devices that you are logged in to, even if access control policies are used to restrict access to the devices. You cannot use Taildrop to send files to and from nodes you have tagged.

Taildrop also requires both devices to be running Tailscale.

#### macOS

Before using Taildrop for the first time, it must be enabled in System Settings > General > Login Items & Extensions > Sharing. Enable sharing for Tailscale.

The macOS System Settings window for the Tailscale extension with 'Sharing' checked.

Send files to other devices by using the right-click Share menu.

A macOS Finder window with a file's context menu open. The 'Share' menu option is selected and opening a second menu. Tailscale is selected in the second menu.

#### iOS

Send files to your other devices using the Share menu. Choose Tailscale and tap the device you'd like to send files to.

An example of the share options for a photo. In the list of applications, the Tailscale option is indicated with a red outline.

> Note:
>
> The first time you use Taildrop, the Tailscale option may be hidden in the More section of the menu. iOS sorts Share apps by frequency of use, and so Tailscale should be visible once you've sent a file.

#### Windows

Send files to other devices by right-clicking on the files and choosing Send with Tailscale from the menu.

A Windows desktop with a file's context menu open. The 'Send with Tailscale...' option is listed.

#### Android

Send files to your other devices using the Share button. Choose Tailscale and tap the device you'd like to send files to.

An example of the share options for a photo. In the list of applications, the Tailscale application is listed.

## Send files with Taildrop (cont. 1)

> Note:
>
> The first time you use Taildrop, the Tailscale option may be hidden in the More section of the Share to Apps list. Android sorts Share apps by frequency of use, and so Tailscale should be visible once you've sent a file.

#### Linux

You can send files using the [tailscale file][docs-cli-file] command of the [command-line interface (CLI)][docs-cli].

```shell
tailscale file cp <files> <name-or-ip>:
```

For example, you can send a text file to your phone with the command:

```shell
tailscale file cp ./my-file.txt my-phone:
```

The last argument is the name of the destination followed by a colon, intended to disambiguate filenames from device names, and to roughly match the scp syntax.

You can find the IP addresses and names of your other nodes using the [tailscale status][docs-cli-status] command.
