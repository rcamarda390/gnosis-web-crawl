---
title: "Taildrop: Resume interrupted transfers"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/taildrop.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Taildrop: Resume interrupted transfers."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-taildrop.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-taildrop-3.md
---

# Taildrop

> Source: https://tailscale.com/docs/features/taildrop.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Taildrop: Resume interrupted transfers.

## Resume interrupted transfers

If your Taildrop file transfer is interrupted, you can retry the transfer and Taildrop will attempt to resume the transmission where it left off. This is especially useful when transferring large files. In most cases, a transfer can be resumed for up to an hour after it failed. For now, Taildrop can resume transfers on all platforms except when a macOS or iOS device is receiving the file.

## Receive files with Taildrop

#### macOS

Files received on macOS will be placed in the ~/Downloads directory.

#### iOS

Files received on iOS will pop up a notification. Opening this notification will show the files in Files.app.

#### Windows

Files received on Windows will be placed in the C:\Users\(username)\Downloads directory if you are running
Tailscale v1.34 or later. If you are running an earlier version, files received will be placed in the C:\Users\(username)\Desktop directory.

#### Android

Files received on Android will pop up a notification. Opening this notification will show the files in the Downloads section of the Files app.

#### Linux

You can receive files using the [tailscale file][docs-cli-file] command of the [command-line interface (CLI)][docs-cli].

```shell
sudo tailscale file get .
```

Where . can be any directory you'd like to copy files to.

Because tailscaled runs as root, files are received by root. In the current version, root has to retrieve the files using sudo.

## Example: Securely transfer sensitive documents from your computer to mobile device for easier on-the-go access

Finding a way to transfer sensitive files (such as medical or tax documents) between your devices can be fairly involved. Cloud-based transfer or file storage solutions carry the security and vulnerability risks of having your documents accessible over the internet. Airdrop works without needing to upload anything to the internet, but only between Apple devices and only when they're close to one another.

Taildrop provides an easy way to share your sensitive files between any of your devices. And no matter where your devices are, the files are sent over encrypted peer-to-peer connections. So, you're guaranteed the only machines that will ever have access to the files during the transfer are the sending and receiving devices.

## Example: Send family photos from your phone to your computer

Taildrop lets you share your photos cross-platform without needing to upload them anywhere.

## Example: Share screenshots to your computer

Ever take screenshots or screen recordings but don't actually need them on the device you captured them on? Here at Tailscale we take a lot of screenshots of our client apps during the development process that we then have to transfer to our computers so we can upload them to a desktop tool such as GitHub or Figma. Taildrop helps you quickly transfer these, so you can seamlessly switch back and forth between working on the sending and receiving devices.
