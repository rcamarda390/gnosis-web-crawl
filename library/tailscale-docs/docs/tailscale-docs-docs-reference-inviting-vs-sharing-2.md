---
title: "Inviting users vs sharing a device: Sharing a device"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/inviting-vs-sharing.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Inviting users vs sharing a device: Sharing a device."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-inviting-vs-sharing.md
---

# Inviting users vs sharing a device

> Source: https://tailscale.com/docs/reference/inviting-vs-sharing.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Inviting users vs sharing a device: Sharing a device.

## Sharing a device

You can [share a device][docs-sharing] with people outside your tailnet without exposing it to the public internet. After you share a device with another Tailscale user, the device appears in their tailnet like any other device, including in the [Machines](https://console.tailscale.com/admin/machines) page of the admin console. Only the people you shared the device with will be able to access it, even if they are in the same tailnet.

Note that both your tailnet and theirs must have [access controls][docs-access-control] that allow connections to the shared device. The default tailnet policy file permits this, but if either tailnet has a custom [policy file][docs-terminology-policy-file], you must make sure it grants access to the shared device.

Sharing a device is best when you're sharing a fixed number of devices and the user doesn't need access to all Tailscale features.

The following table lists the pros and cons of sharing a device (instead of inviting a user).

| Pros                                                           | Cons                                                            |
| ------------------------------------------------------------------ | ------------------------------------------------------------------- |
| User can access one or a small fixed number of devices.            | Can't access devices behind [subnet routers][docs-subnets].         |
| User can access the device while connected to a different tailnet. | Can't use Tailscale features like [Taildrop][docs-taildrop].        |
| Doesn't increase the user count of your tailnet.                   | Can't add new devices.                                              |
|                                                                    | Can't use access control policies to allow access to other devices. |

[ar-inviting-a-user]: #inviting-a-user

[ar-sharing-a-device]: #sharing-a-device

[docs-access-control]: /docs/features/access-control

## Sharing a device (cont. 1)

[docs-invite-any-user]: /docs/features/sharing/how-to/invite-any-user

[docs-sharing]: /docs/features/sharing

[docs-subnets]: /docs/features/subnet-routers

[docs-taildrop]: /docs/features/taildrop

[docs-terminology-policy-file]: /docs/reference/glossary#tailnet-policy-file

[docs-user-roles-members]: /docs/reference/user-roles#member

[docs-user-roles]: /docs/reference/user-roles
