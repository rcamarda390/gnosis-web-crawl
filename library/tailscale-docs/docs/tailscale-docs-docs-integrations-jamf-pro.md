---
title: "Restrict device access with Jamf Pro"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/jamf-pro.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Restrict device access with Jamf Pro."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-jamf-pro-2.md
---

# Restrict device access with Jamf Pro

> Source: https://tailscale.com/docs/integrations/jamf-pro.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Restrict device access with Jamf Pro.

Last validated Jan 28, 2026

> Note: This integration is available for [the Standard, Premium, and Enterprise plans](https://tailscale.com/pricing).

[Jamf Pro][xt-jamfpro] collects a series of signals from the MDM profile installed on devices and these signals can be used to determine the security posture of a device. Tailscale can fetch these signals from Jamf Pro and use them as device posture attributes in access rules, which can allow organizations to grant access to sensitive resources only to devices that have a high enough level of trust.

You can achieve this Tailscale's [device posture management][docs-device-posture] features:

* [Device Identity Collection][docs-device-identity-collection], which collects identifiers (for example, serial numbers), used to match devices in Tailscale to devices in Jamf Pro.
* Jamf Pro posture integration, which synchronizes signals from Jamf Pro to device posture attributes in Tailscale.
* [Posture conditions in access rules][docs-device-posture-postures-and-conditions], which lets you configure access restrictions based on device attributes.

This guide explains how to enable Device Identity collection for your Tailscale network (tailnet) and configure Jamf Pro posture integration.

## What is Jamf Pro posture integration?

The Jamf Pro integration syncs data between Jamf Pro and Tailscale on a recurring schedule.
During each sync, Tailscale performs the following actions:

1. Fetches a list of hosts and their reported data from your Jamf Pro account.
2. Matches Jamf Pro devices to devices in your tailnet based on serial numbers.
3. Writes the Jamf Pro data to device posture attributes on each matched device.

The integration writes the following device posture attributes to matched devices:

\[Missing snippet: attributes-jamfpro.mdx]

## Prerequisites

Before you can set up the Jamf Pro integration, make sure you have:

* [Device Identity Collection][docs-device-identity-collection] enabled, and devices in your tailnet are reporting identifiers.
* A Jamf Pro account for which you have permission to create an API token.

## Create Jamf Pro API Token

To authenticate your Jamf Pro account with Tailscale, you'll need to create a Jamf Pro API Token.
The Jamf Pro integration uses these to fetch a list of devices and their data from Jamf Pro.

To create a Jamf Pro API Token:

1. In Jamf Pro, in the left-hand panel, select Settings.

2. Select API roles and clients.

3. Select + New in the upper right corner.

4. Add a Display Name for the API role and add "Read Computers" to Privileges  and then select Save.

5. Go back to the API roles and clients screen and select API Clients and select + New in the upper right corner.

6. Add a Display Name for the API Client and select the API Role created in the previous step, toggle Enable API client, and then select Save.

The Jamf Pro Add an API client dialog

7. Select Generate client secret and select Create secret in the pop-up dialog. Make sure to copy the Client ID and Client Secret for use in the next section.

## Configure Jamf Pro posture integration

To configure Tailscale to fetch data about devices from Jamf Pro:

1. Open the [Device management](https://console.tailscale.com/admin/settings/device-management) page of the Tailscale admin console.

2. Under the Device Posture Integrations section, locate the Jamf Pro integration, then select Connect.

3. Enter your Jamf API URL, the URL you use to access the Jamf Pro console.

4. Enter your Client ID.

5. Enter your Client Secret.

The configuration screen for connecting to Jamf Pro from the Tailscale admin console.

6. Select Connect to Jamf.
