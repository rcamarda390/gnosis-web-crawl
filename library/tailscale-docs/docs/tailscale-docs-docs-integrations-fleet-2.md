---
title: "Restrict device access with Fleet: Create Fleet policies"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/fleet.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Restrict device access with Fleet: Create Fleet policies."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-fleet.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-fleet-3.md
---

# Restrict device access with Fleet

> Source: https://tailscale.com/docs/integrations/fleet.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Restrict device access with Fleet: Create Fleet policies.

## Create Fleet policies

[Fleet policies][xt-fleet-policies] let you monitor whether your devices meet specific security and compliance criteria.
These policies are specific to your Fleet account.

The Fleet integration can add [device attributes][docs-node-attributes] to devices that are passing Fleet policies.

To enable adding these device attributes, add the string Tailscale: fleetPolicy:{attributeName} to your Fleet policy description.

* For each Fleet policy a device passes, the Fleet integration will add a fleetPolicy:{attributeName} = true device attribute to that device.
* For each Fleet policy a device fails, the Fleet integration will add a fleetPolicy:{attributeName} = false device attribute to that device.
* If multiple Fleet policies have the same Tailscale: fleetPolicy:{attributeName} string in their policy description, the device attribute will be true if any of the matching policies are passing, otherwise false.

You can check for the presence of a given Fleet policy in a device's attributes in access rules, then adjust its access accordingly.

The Fleet configuration panel showing a policy which includes \Tailscale: fleetPolicy:builtinAntivirus\ to set a \fleetPolicy:builtinAntivirus\ device attribute on passing devices.

## Configure Fleet posture integration

To configure Tailscale to fetch data about devices from Fleet:

1. Open the [Device management](https://console.tailscale.com/admin/settings/device-management) page of the Tailscale admin console.

2. Under the Device Posture Integrations section, locate the Fleet integration, then select Connect.

3. Enter your Fleet URL and API Token.

The configuration screen for connecting to Fleet from the Tailscale admin console.

4. Select Connect to Fleet.

## Review the integration status

Next, check to make sure the Fleet integration has run successfully.

1. Go to the Device Posture Integrations section of the [Device management](https://console.tailscale.com/admin/settings/device-management) page.
2. Locate the Fleet integration under the Integrations section.

After the Fleet integration runs successfully, it shows the time of the most recent sync, the number of synced devices, and any errors that occurred while synchronizing.

Integrations: Fleet: Last sync 4 minutes ago, 1 match between 2 Tailscale devices with identifies and 4 Fleet hosts

## Check device attributes

After you set up the Fleet integration, you can confirm that Tailscale is writing the new device attributes for your Fleet devices from the Tailscale admin console.

1. Open the [Machines](https://console.tailscale.com/admin/machines) page of the Tailscale admin console.
2. Select a device to inspect.
3. Check the device attributes for the device in the Machine Details section. This section should include the set of fleet: and fleetPolicy: attributes listed previously.

View of the machine attributes in the Machines page.

> Tip:
>
> You can also check device attributes using the [Tailscale API][co-device-posture-get-via-api].
