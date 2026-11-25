---
title: "Restrict device access with CrowdStrike ZTA scores: Review the integration status"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/crowdstrike-zta.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Restrict device access with CrowdStrike ZTA scores: Review the integration status."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-crowdstrike-zta.md
---

# Restrict device access with CrowdStrike ZTA scores

> Source: https://tailscale.com/docs/integrations/crowdstrike-zta.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Restrict device access with CrowdStrike ZTA scores: Review the integration status.

## Review the integration status

Next, check to ensure the CrowdStrike Falcon integration has run successfully.

1. Go to the Device Posture Integrations section of the [Device management](https://console.tailscale.com/admin/settings/device-management) page.
2. Locate the CrowdStrike Falcon integration under the Integrations section.

After the CrowdStrike Falcon integration runs successfully, it shows the time of the most recent sync, the number of synced devices, and any errors that occurred while synchronizing.

Integrations: CrowdStrike Falcon: Last sync 4 minutes ago, 1 match between 2 Tailscale devices with identifies and 3 CrowdStrike Falcon hosts.

## Check device attributes

After you set up the CrowdStrike Falcon integration, you can confirm that Tailscale is writing the new device attribute for your CrowdStrike Falcon devices from the Tailscale admin console.

1. Open the [Machines](https://console.tailscale.com/admin/machines) page of the Tailscale admin console.
2. Select a device to inspect.
3. The device attributes for the device are in the Machine Details section. This should include the falcon:ztaScore attribute.

Attributes. falcon:ztaScore: 64. node:os: linux. node:osVersion: 5.19.0-46-generic. node:tsReleaseTrack: stable. node:tsVersion: 1.53.20.

> Tip:
>
> You can also check device attributes using the [Tailscale API][co-device-posture-get-via-api].

## Adjust Tailscale access rules

After you set up the CrowdStrike Falcon posture integration, and your devices have device posture attributes that reflect their signals as reported by CrowdStrike Falcon, you can use those device posture attributes as part of your posture rules.

For example, to only permit access to tag:production from devices that have a CrowdStrike ZTA score of 70 or higher, you can create a new posture and use it as part of a corresponding access rule:

```json
"postures": {
  "posture:trusted": ["falcon:ztaScore >= 70"],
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

[xt-crowdstrike-zero-trust]: https://www.crowdstrike.com/press-releases/crowdstrike-extends-zero-trust-to-endpoint-devices
