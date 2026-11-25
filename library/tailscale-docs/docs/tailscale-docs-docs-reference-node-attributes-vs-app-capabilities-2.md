---
title: "Node attributes vs. grant app capabilities: Choosing between them"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/node-attributes-vs-app-capabilities.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Node attributes vs. grant app capabilities: Choosing between them."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-node-attributes-vs-app-capabilities.md
---

# Node attributes vs. grant app capabilities

> Source: https://tailscale.com/docs/reference/node-attributes-vs-app-capabilities.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Node attributes vs. grant app capabilities: Choosing between them.

## Choosing between them

Use a node attribute when the capability is true of the device regardless of what it connects to. Use a grant app capability when the capability applies only along a specific source-to-destination path.

| Aspect                | Node attribute                                       | Grant app capability                                                                                                |
| --------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| Attaches to           | A device                                             | A connection between two devices                                                                                    |
| Policy file section   | nodeAttrs                                          | grants (the app field)                                                                                          |
| Selected by           | Device identity (target: tag, user, group, or *) | A src → dst relationship                                                                                        |
| Conditional filtering | None, selected by target identity alone            | Scope by [device posture][docs-device-posture] (srcPosture) or route through specific devices ([via][docs-via]) |
| Scope                 | Applies wherever the device connects                 | Applies only when a src device reaches a dst device                                                             |
| Examples              | Funnel, app connectors                               | Peer relay usage                                                                                                    |

Placement determines scope, so putting a capability in the wrong section changes which devices have it and when:

## Choosing between them (cont. 1)

* A connection capability written as a node attribute loses its boundary. The attribute applies by identity alone, with no src or dst, so the device carries the capability toward every destination it reaches rather than only the path you intended.
* A device property written as a grant app capability gains a boundary it should not have. The grant takes effect only when a listed src reaches a listed dst, so the capability is absent on every other connection, even though the property is meant to be true of the device everywhere.

## Related

* [Node attributes reference][docs-node-attributes]: the full nodeAttrs syntax and the available attributes.
* [Application capabilities][docs-grants-app-capabilities]: how the app map works and the built-in Tailscale capabilities.
* [Grants][docs-grants]: the access control syntax that scopes capabilities to src → dst connections.
* [Grants vs. ACLs][docs-grants-vs-acls]: a related comparison of Tailscale's two access control methods.
* [Device provisioning with OAuth apps][docs-device-provisioning]: how custom node attributes are automatically assigned to devices at provision time.

[docs-app-connectors]: /docs/features/app-connectors

[docs-device-posture]: /docs/features/device-posture

[docs-device-provisioning]: /docs/features/oauth-apps/device-provisioning

[docs-funnel]: /docs/features/tailscale-funnel

[docs-grants-app-capabilities]: /docs/features/access-control/grants/grants-app-capabilities

[docs-grants-vs-acls]: /docs/reference/grants-vs-acls

[docs-grants]: /docs/features/access-control/grants

[docs-node-attributes]: /docs/reference/syntax/policy-file#nodeattrs

[docs-peer-relay]: /docs/features/peer-relay

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[docs-via]: /docs/features/access-control/grants/grants-via
