---
title: "Restrict device access with Huntress"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/huntress.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Restrict device access with Huntress."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-huntress-2.md
---

# Restrict device access with Huntress

> Source: https://tailscale.com/docs/integrations/huntress.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Restrict device access with Huntress.

Last validated Feb 2, 2026

> Note: This integration is available for [the Standard, Premium, and Enterprise plans](https://tailscale.com/pricing).

[Huntress Managed EDR][xt-huntress] is a cybersecurity solution that collects signals from enrolled devices (from its agent installed on each device).

Tailscale can fetch these signals from Huntress and use them as device posture attributes in access rules, which you can then use to only grant access to sensitive resources based on each device's level of trust.

You can achieve this Tailscale's [device posture management][docs-device-posture] features:

* [Device Identity Collection][docs-device-identity-collection], which collects identifiers (for example, serial numbers), used to match devices in Tailscale to devices in Huntress.
* Huntress posture integration, which synchronizes signals from Huntress to device posture attributes in Tailscale.
* [Posture conditions in access rules][docs-device-posture-postures-and-conditions], which lets you configure access restrictions based on device attributes.

This guide explains how to enable Device Identity collection for your tailnet and configure Huntress posture integration.

## What is Huntress posture integration?

The integration syncs data between Huntress and Tailscale on a recurring schedule.
During each sync, Tailscale performs the following actions:

1. Fetches a list of agents and their reported data from your Huntress account.
2. Matches Huntress devices to devices in your tailnet based on serial numbers.
3. Writes the Huntress data to device posture attributes on each matched device.

The integration writes the following device posture attributes to matched devices:

| Attribute key               | Description                        | Allowed values                                                        |
| ------------------------------- | -------------------------------------- | ------------------------------------------------------------------------- |
| huntress:defenderStatus       | Status of Microsoft Defender AV        | Incompatible, Unhealthy, Protected, Unmanaged                     |
| huntress:defenderPolicyStatus | Policy status of Microsoft Defender AV | Unknown, Non Compliant, Compliant, Pending, Gpo Conflict        |
| huntress:firewallStatus       | Whether the firewall is enabled        | Disabled, Enabled, Pending Isolation, Isolated, Pending Release |

## Prerequisites

Before you can set up the Huntress integration, make sure you have:

* [Device Identity Collection][docs-device-identity-collection] is enabled, and devices in your tailnet are reporting identifiers
* A Huntress account for which you have permission to create an API key and secret.

## Create Huntress API key and API secret

To authenticate your Huntress account with Tailscale, you'll need to create a Huntress API key and secret. The Huntress integration uses these to fetch a list of agents and their data from Huntress.

To create a Huntress API key and secret:

1. Go to the Huntress website and log in to your account.

2. In the top right-hand menu, select API Credentials.

3. Under User API Credentials, select + Add.

4. Under User, select a user who has permission to access all your Huntress agents, and select Create. Tailscale recommends using a dedicated read-only user for your Tailscale API key.

5. Make sure to copy the API Key and API Secret. You need these to configure the Huntress integration in the Tailscale admin console.
