---
title: "Secure node state storage"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/secure-node-state-storage.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Secure node state storage."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-secure-node-state-storage-2.md
---

# Secure node state storage

> Source: https://tailscale.com/docs/features/secure-node-state-storage.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secure node state storage.

Last validated Jan 12, 2026

Tailscale node state contains [node keys][docs-node-keys] and other sensitive data necessary for identifying the device to your Tailscale network (known as a [tailnet][docs-tailnet]) and for encrypting and decrypting traffic to other devices in the tailnet. This document covers how to configure Tailscale to encrypt the node state.

> Note: Secure node state storage is available for [all plans](https://tailscale.com/pricing).

## Why it matters

Secure node state storage can help protect against a malicious actor copying node state from one device to another, effectively cloning the node. By using [platform-specific][ar-platform-support] capabilities, Tailscale ensures node state encrypts at rest, making theft from disk and node cloning more difficult.

## Platform support

Secure node state storage implementations vary by platform and Tailscale client version.

| Platform                                    | Implementation                                                  | Version support                            |
| ----------------------------------------------- | ------------------------------------------------------------------- | ---------------------------------------------- |
| Android                                         | [EncryptedSharedPreferences][xt-android-encryptedsharedpreferences] | All versions                                   |
| Linux                                           | [Trusted Platform Module (TPM)][xt-trusted-platform-module]         | Tailscale [v1.86][co-changelog-1.86] and later |
| macOS/iOS/tvOS from Mac App Store               | [Keychain][xt-apple-keychain]                                       | All versions                                   |
| [macOS standalone][docs-mac-variant-standalone] | [Keychain][xt-apple-keychain]                                       | Tailscale [v1.86][co-changelog-1.86] and later |
| Windows                                         | TPM                                                                 | Tailscale [v1.86][co-changelog-1.86] and later |

## Prerequisites

* Refer to [platform support][ar-platform-support] for the minimum required Tailscale version for your client platforms.
* On Linux and Windows, your device must have a functioning TPM 2.0 device.

## Configure secure node state storage

Configuration of node state storage differs by platform and version:

* Tailscale 1.90.2 to 1.92.4: node state storage encryption is enabled by default on all supported platforms.
* Tailscale 1.92.5 or later: node state storage encryption is opt-in on Windows and Linux, and enabled by default on all other supported platforms.

### Android

Secure node state storage encrypts by default and does not require extra configuration.

### Linux

Configure secure node state storage by passing the [--encrypt-state][docs-tailscaled-flags] flag to tailscaled. Apply the changes by [restarting tailscaled][docs-tailscaled-stop-and-start].

### macOS/iOS/tvOS (from Mac App Store)

Secure node state storage encrypts by default and does not require extra configuration.

### macOS standalone

Configure secure node state storage by setting the [EncryptState][docs-mdm-key-encrypt-state] system policy. Apply the changes by [restarting tailscaled][docs-tailscaled-stop-and-start]. Refer to [Deploy Tailscale on macOS using MDM][docs-mdm-macos] for how to configure this on macOS.

### Windows

Configure secure node state storage by setting the [EncryptState][docs-mdm-key-encrypt-state] system policy. Apply the changes by [restarting tailscaled][docs-tailscaled-stop-and-start]. Refer to [Deploy Tailscale on Windows using MDM][docs-mdm-windows] for how to configure this on Windows.

## Disabling secure node state storage

On supported platforms, disabling secure node state storage will migrate encrypted state to the prior plaintext format.

## Device posture attribute

Devices have a node:tsStateEncrypted [device posture attribute][docs-device-posture-attributes] indicating whether the Tailscale node state encrypts.
