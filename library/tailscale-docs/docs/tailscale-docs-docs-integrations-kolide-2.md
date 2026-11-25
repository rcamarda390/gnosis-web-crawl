---
title: "Restrict device access with 1Password Extended Access Management (XAM): Review the integration status"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/kolide.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Restrict device access with 1Password Extended Access Management (XAM): Review the integration status."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-kolide.md
---

# Restrict device access with 1Password Extended Access Management (XAM)

> Source: https://tailscale.com/docs/integrations/kolide.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Restrict device access with 1Password Extended Access Management (XAM): Review the integration status.

## Review the integration status

Next, check to ensure the 1Password XAM (Kolide) integration has run successfully.

1. Go to the Device Posture Integrations section of the [Device management](https://console.tailscale.com/admin/settings/device-management) page.
2. Locate the 1Password XAM (Kolide) integration under the Integrations section.

After the 1Password XAM (Kolide) integration runs successfully, it shows the time of the most recent sync, the number of synced devices, and any errors that occurred while synchronizing.

Integrations: 1Password XAM (Kolide): Last sync 4 minutes ago, 1 match between 2 Tailscale devices with identifies and 3 1Password XAM (Kolide) devices

## Check device attributes

After you set up the 1Password XAM (Kolide) integration, you can confirm that Tailscale is writing the new device attributes for your 1Password XAM (Kolide) devices from the Tailscale admin console.

1. Open the [Machines](https://console.tailscale.com/admin/machines) page of the Tailscale admin console.
2. Select a device to inspect.
3. The device attributes for the device are in the Machine Details section. This should include the set of kolide: attributes listed previously.

View of the machine attributes in the Machines page.

> Tip:
>
> You can also check device attributes using the [Tailscale API][co-device-posture-get-via-api].

## Adjust Tailscale access rules

After you set up the 1Password XAM (Kolide) posture integration, and your devices have device posture attributes that reflect their signals as reported by 1Password XAM (Kolide), you can use those device posture attributes as part of your posture rules.

For example, to only permit access to tag:production from devices that are reported as good by the 1Password XAM (Kolide) agent, you can create a new posture and use it as part of a corresponding access rule:

```json
"postures": {
  "posture:trusted": [
    "kolide:authState != 'Blocked'",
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

[co-device-posture-get-via-api]: /api#tag/devices/GET/device/{deviceId}/attributes

[docs-device-identity-collection]: /docs/features/access-control/device-management/how-to/manage-identity

[docs-device-posture-postures-and-conditions]: /docs/features/device-posture/postures-in-access-rules

[docs-device-posture]: /docs/features/device-posture

[xt-1p-xam]: https://1password.com/xam

[xt-kolide-app]: https://app.kolide.com/

[xt-kolide]: https://kolide.com/
