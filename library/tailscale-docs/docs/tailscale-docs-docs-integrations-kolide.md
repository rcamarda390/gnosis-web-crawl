---
title: "Restrict device access with 1Password Extended Access Management (XAM)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/kolide.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Restrict device access with 1Password Extended Access Management (XAM)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-kolide-2.md
---

# Restrict device access with 1Password Extended Access Management (XAM)

> Source: https://tailscale.com/docs/integrations/kolide.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Restrict device access with 1Password Extended Access Management (XAM).

Last validated Jan 28, 2026

> Note: This integration is available for [the Standard, Premium, and Enterprise plans](https://tailscale.com/pricing).

[1Password Extended Access Management][xt-1p-xam] (previously, [Kolide][xt-kolide]) collects a series of signals from its agent installed on each device that can be used to determine the security posture of a device. Tailscale can fetch these signals from XAM and use them as device posture attributes in access rules, which can then be used by organizations to grant access to sensitive resources only to devices that have a high level of trust.

You can achieve this Tailscale's [device posture management][docs-device-posture] features:

* [Device Identity Collection][docs-device-identity-collection], which collects identifiers (for example, serial numbers), used to match devices in Tailscale to devices in XAM.
* XAM posture integration, which synchronizes signals from XAM to device posture attributes in Tailscale.
* [Posture conditions in access rules][docs-device-posture-postures-and-conditions], which lets you configure access restrictions based on device attributes.

This guide explains how to enable Device Identity collection for your Tailscale network (tailnet) and configure XAM posture integration.

## What is 1Password XAM (Kolide) posture integration?

The 1Password XAM (Kolide) integration syncs data between XAM and Tailscale on a recurring schedule.
During each sync, Tailscale performs the following actions:

1. Fetches a list of hosts and their reported data from your XAM account.
2. Matches XAM devices to devices in your tailnet based on serial numbers.
3. Writes the XAM data to device posture attributes on each matched device.

The integration writes the following device posture attributes to matched devices:

\[Missing snippet: attributes-kolide.mdx]

## Prerequisites

Before you can set up the 1Password XAM (Kolide) integration, make sure you have:

* [Device Identity Collection][docs-device-identity-collection] enabled, and devices in your tailnet are reporting identifiers.
* A 1Password XAM (Kolide) account for which you have permission to create an API token.

## Create 1Password XAM (Kolide) API Key

To authenticate your 1Password XAM (Kolide) account with Tailscale, you'll need to create a 1Password XAM (Kolide) API Key.
The 1Password XAM (Kolide) integration uses these to fetch a list of devices and their data from 1Password XAM (Kolide).

To create a 1Password XAM (Kolide) API Key:

1. Select your user avatar in the upper-right corner of the [1Password XAM (Kolide) UI][xt-kolide-app].

2. In the dropdown menu, select Settings.

3. In the menu on the left, select Developers.

4. In the sub-menu that appears, select API Keys.

5. On the next screen, select Create New Key.

6. In the modal that appears, provide a name for the Key and the name of a XAM administrator who will be responsible for the API Key's usage, and select Save.

7. Once saved, the secret token is available in the table. Select the duplicate button to copy the token to your clipboard.

## Configure 1Password XAM (Kolide) posture integration

To configure Tailscale to fetch data about devices from 1Password XAM (Kolide):

1. Open the [Device management](https://console.tailscale.com/admin/settings/device-management) page of the Tailscale admin console.

2. Under the Device Posture Integrations section, locate the 1Password XAM (Kolide) integration, then select Connect.

3. Enter your API Key.

The configuration screen for connecting to 1Password XAM (Kolide) from the Tailscale admin console.

4. Select Connect to 1Password XAM (Kolide).
