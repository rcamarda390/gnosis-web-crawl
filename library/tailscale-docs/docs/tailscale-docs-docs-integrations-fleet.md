---
title: "Restrict device access with Fleet"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/fleet.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Restrict device access with Fleet."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-fleet-2.md
---

# Restrict device access with Fleet

> Source: https://tailscale.com/docs/integrations/fleet.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Restrict device access with Fleet.

Last validated Jan 29, 2026

> Note: This integration is available for [the Standard, Premium, and Enterprise plans](https://tailscale.com/pricing).

[Fleet Device Management][xt-fleet] collects a series of signals from its agent installed on each device that can be used to determine the security posture of a device.

Tailscale can fetch these signals from Fleet and use them as device posture attributes in access rules, which can then be used by organizations to grant access to sensitive resources only to devices that have a high level of trust.

You can achieve this with Tailscale's [device posture management][docs-device-posture] features:

* [Device Identity Collection][docs-device-identity-collection], which collects identifiers (for example, serial numbers), used to match devices in Tailscale to devices in Fleet.
* Fleet posture integration, which synchronizes signals from Fleet to device posture attributes in Tailscale.
* [Posture conditions in access rules][docs-device-posture-postures-and-conditions], which lets you configure access restrictions based on device attributes.

This guide explains how to enable Device Identity collection for your Tailscale network (tailnet) and configure Fleet posture integration.

## What is Fleet posture integration?

The Fleet integration syncs data between Fleet and Tailscale on a recurring schedule.
During each sync, Tailscale performs the following actions:

1. Fetches a list of hosts and their reported data from your Fleet account.
2. Matches Fleet devices to devices in your tailnet based on serial numbers.
3. Writes the Fleet data to device posture attributes on each matched device.

The integration writes the following device posture attributes to matched devices:

\[Missing snippet: attributes-fleet.mdx]

## Prerequisites

Before you set up the Fleet integration, make sure you have:

* [Device Identity Collection][docs-device-identity-collection] enabled, with devices in your tailnet reporting identifiers.
* A Fleet user account with the [Admin role][xt-fleet-roles] to create an API-only user for the integration.
* A Tailscale user account with the [Admin role][docs-user-roles-admin] in the tailnet where you want to configure the integration.

## Configure the Fleet integration

Tailscale uses a Fleet API token to authenticate with Fleet and fetch a list of devices and their data.

To connect Fleet to Tailscale, first create an API-only user and generate its API token in Fleet. Then enter the token and your Fleet URL in the Tailscale admin console. Tailscale uses these details to fetch device data from Fleet.

In Fleet:

1. Create an API-only user for the Tailscale integration.
2. Assign the Admin role to that API-only user in Fleet.
3. Generate an API token for that API-only user in Fleet.

In Tailscale:

1. Open the [Device management](https://console.tailscale.com/admin/settings/device-management) page of the admin console.
2. Under Device Posture Integrations, locate the Fleet integration and select Connect.
3. Enter your Fleet URL and the API Token generated in Fleet.
4. Select Connect to Fleet.

Refer to the [Fleet documentation][xt-fleet-api-only-user] for instructions on creating an API-only user and generating an API token.
