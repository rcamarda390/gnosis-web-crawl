---
title: "Restrict device access with Huntress: Find your Huntress Organization ID"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/huntress.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Restrict device access with Huntress: Find your Huntress Organization ID."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-huntress.md
---

# Restrict device access with Huntress

> Source: https://tailscale.com/docs/integrations/huntress.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Restrict device access with Huntress: Find your Huntress Organization ID.

## Find your Huntress Organization ID

You can specify a Huntress Organization ID to limit the integration to a specific organization associated with your Huntress account.You might consider doing this if you have multiple organizations within Huntress, but only need to connect one of them to Tailscale.

To find your Huntress organization ID:

1. Go to the Huntress website and log in to your account.
2. In the top right-hand menu, select Organizations.
3. In the list of organizations, select the organization you plan to use with Tailscale.
4. In the URL, look for the number after /org/. For example, if the URL is https://example.huntress.io/org/123456, the Organization ID is 123456.
5. Save this ID so you can use it when you configure the Huntress integration in Tailscale.

## Configure Huntress posture integration

To configure Tailscale to fetch data about devices from Huntress:

1. Open the [Device management](https://console.tailscale.com/admin/settings/device-management) page of the Tailscale admin console.
2. Under the Device Posture Integrations section, locate the Huntress integration, then select Connect.
3. Enter your API Key and API Secret.
4. (Optional) Enter your [Organization ID][ar-find-your-huntress-organization-id] to limit the integration to a specific organization associated with your Huntress account.
5. Select Connect to Huntress.

## Check the integration status

Next, check to ensure the Huntress integration has run successfully.

1. Go to the Device Posture Integrations section of the [Device management](https://console.tailscale.com/admin/settings/device-management) page.
2. Locate the Huntress integration under the Integrations section.

After the Huntress integration runs successfully, it shows the time of the most recent sync, the number of synced devices, and any errors that occurred while synchronizing.

Integrations: Huntress: Last sync 4 minutes ago, 1 match between 2 Tailscale devices with identities and 3 Huntress agents.

## Check device attributes

After you set up the Huntress integration, you can confirm that Tailscale is writing the new device attributes for your Huntress devices from the Tailscale admin console.

1. Open the [Machines](https://console.tailscale.com/admin/machines) page of the Tailscale admin console.
2. Select a device to inspect.
3. The device attributes for the device are in the Machine Details section. This should include the set of huntress: attributes listed previously.

View of the machine attributes in the Machines page.

> Tip:
>
> You can also check device attributes using the [Tailscale API][co-device-posture-get-via-api].

## Adjust Tailscale access rules

After you configure Huntress posture integration, and your devices have device posture attributes that reflect their signals as reported by Huntress, you can use those device posture attributes as part of your posture rules.

For example, to only permit access to tag:production from devices that have antivirus (AV) scanning and firewall enabled, you can create a new posture and use it as part of a corresponding access rule:

```json
"postures": {
  "posture:trusted": [
    "huntress:defenderStatus == 'Healthy'",
    "huntress:firewallStatus == 'Enabled'",
  ],
},
"grants": [
  {
    "src": ["autogroup:member"],
    "dst": ["tag:production"],
    "ip": ["*"],
    "srcPosture": ["posture:trusted"]
  }
]
```

\[Missing snippet: visual\_policy\_editor.mdx]

\[Missing snippet: sync-schedule.mdx]

\[Missing snippet: auditlogs-integrations.mdx]

[ar-find-your-huntress-organization-id]: #find-your-huntress-organization-id

[co-device-posture-get-via-api]: /api#tag/devices/GET/device/{deviceId}/attributes

[docs-device-identity-collection]: /docs/features/access-control/device-management/how-to/manage-identity

[docs-device-posture]: /docs/features/device-posture

[docs-device-posture-postures-and-conditions]: /docs/features/device-posture/postures-in-access-rules

[xt-huntress]: https://www.huntress.com/platform/managed-edr
