---
title: "Restrict device access with Fleet: Adjust Tailscale access rules"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/fleet.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Restrict device access with Fleet: Adjust Tailscale access rules."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-fleet.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-fleet-2.md
---

# Restrict device access with Fleet

> Source: https://tailscale.com/docs/integrations/fleet.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Restrict device access with Fleet: Adjust Tailscale access rules.

## Adjust Tailscale access rules

After you set up the Fleet posture integration, and your devices have device posture attributes that reflect their signals as reported by Fleet, you can use those device posture attributes as part of your posture rules.

For example, to only permit access to tag:production from devices that are managed by Fleet, you can create a new posture and use it as part of a corresponding access rule:

```json
"postures": {
  "posture:managed": [
    "fleet:present",
  ],
},
"grants": [
  {
    "src": ["autogroup:member"],
    "dst": ["tag:production"],
    "ip": ["*"],
    "srcPosture": ["posture:managed"]
  }
]
```

\[Missing snippet: visual\_policy\_editor.mdx]

\[Missing snippet: sync-schedule.mdx]

\[Missing snippet: auditlogs-integrations.mdx]

[co-device-posture-get-via-api]: /api#tag/devices/GET/device/{deviceId}/attributes

[docs-device-identity-collection]: /docs/features/access-control/device-management/how-to/manage-identity

[docs-device-posture]: /docs/features/device-posture

[docs-device-posture-postures-and-conditions]: /docs/features/device-posture/postures-in-access-rules

[docs-node-attributes]: /docs/reference/syntax/policy-file#nodeattrs

[docs-user-roles-admin]: /docs/reference/user-roles#admin

[xt-fleet]: https://fleetdm.com/

[xt-fleet-api-only-user]: https://fleetdm.com/guides/fleetctl#using-fleetctl-with-an-api-only-user

[xt-fleet-policies]: https://fleetdm.com/securing/what-are-fleet-policies

[xt-fleet-roles]: https://fleetdm.com/guides/role-based-access
