---
title: "Trust credentials: Legacy scopes (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/trust-credentials.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Trust credentials: Legacy scopes (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-trust-credentials.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-trust-credentials-5.md
---

# Trust credentials

> Source: https://tailscale.com/docs/reference/trust-credentials.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Trust credentials: Legacy scopes (cont. 1).

## Legacy scopes (cont. 1)

/api/v2/tailnet/{tailnet}/devices
/api/v2/tailnet/{tailnet}/acl
/api/v2/tailnet/{tailnet}/acl/preview
/api/v2/tailnet/{tailnet}/acl/validate
/api/v2/tailnet/{tailnet}/keys/{keyId} (for itself only)
/api/v2/device/{deviceId}/attributes

devices

The credential has access to read the list of devices in the tailnet, authorize or remove machines, create auth keys, and manipulate tags and attributes on devices.
You must select one or more tags when you create a credential with the devices scope.
Auth keys created with this credential must have those exact tags, or tags owned by the credential's tags

/api/v2/tailnet/{tailnet}/devices
/api/v2/device/{deviceId}
/api/v2/device/{deviceId}/attributes
/api/v2/device/{deviceId}/attributes/{attributeKey}
/api/v2/device/{deviceId}/authorized
/api/v2/device/{deviceId}/key
/api/v2/device/{deviceId}/tags
/api/v2/tailnet/{tailnet}/keys (only auth keys, not access tokens)
/api/v2/tailnet/{tailnet}/keys/* (only auth keys, not access tokens)
/api/v2/tailnet/{tailnet}/keys/{keyId} (for itself only)

devices:read

The credential has access to read the list of devices, auth keys, attributes, and tags in the tailnet.

/api/v2/tailnet/{tailnet}/devices
/api/v2/device/{deviceId}
/api/v2/device/{deviceId}/attributes
/api/v2/device/{deviceId}/key
/api/v2/device/{deviceId}/tags
/api/v2/tailnet/{tailnet}/keys (only auth keys, not access tokens)
/api/v2/tailnet/{tailnet}/keys/* (only auth keys, not access tokens)
/api/v2/tailnet/{tailnet}/keys/{keyId} (for itself only)

dns

The credential has access to read or modify DNS settings.

/api/v2/tailnet/{tailnet}/dns/*
/api/v2/tailnet/{tailnet}/keys/{keyId} (for itself only)

dns:read

The credential has access to read DNS settings.

/api/v2/tailnet/{tailnet}/dns/*
/api/v2/tailnet/{tailnet}/keys/{keyId} (for itself only)

routes

The credential has access to read or modify subnet router settings, approve and revoke subnet routes, and approve and revoke exit nodes.

## Legacy scopes (cont. 2)

/api/v2/tailnet/{tailnet}/devices
/api/v2/device/{deviceId}/routes
/api/v2/tailnet/{tailnet}/keys/{keyId} (for itself only)

routes:read

The credential has access to read subnet router settings and exit node settings.

/api/v2/tailnet/{tailnet}/devices
/api/v2/device/{deviceId}/routes
/api/v2/tailnet/{tailnet}/keys/{keyId} (for itself only)

logs:read

The credential has access to read configuration audit logs.

/api/v2/tailnet/{tailnet}/logs
/api/v2/tailnet/{tailnet}/keys/{keyId} (for itself only)

network-logs:read
The credential has access to read network flow logs.

/api/v2/tailnet/{tailnet}/network-logs
/api/v2/tailnet/{tailnet}/keys/{keyId} (for itself only)

## Legacy scope equivalents

The following table maps legacy scope IDs to the newer equivalents.

| Legacy scope ID                                          | New scope ID                 |
| -------------------------------------------------------- | ---------------------------- |
| devices (for creating authentication keys)             | auth_keys                  |
| devices (for device posture attributes)                | devices:posture_attributes |
| devices (for managing device lifecycle and properties) | devices:core               |
| routes                                                 | devices:routes             |
| acl                                                    | policy_file                |
| logs                                                   | logs:configuration         |
| network-logs                                           | logs:network               |

[ar-revoke-a-trust-credential]: #revoke-a-trust-credential

[ar-scopes]: #scopes

[ar-legacy-scopes]: #legacy-scopes

[co-api]: /api

[docs-api]: /docs/reference/tailscale-api

[docs-audit-logging]: /docs/features/logging/audit-logging

[docs-oauth-clients]: /docs/features/oauth-clients

[docs-workload-identity]: /docs/features/workload-identity-federation

[ln-principle-of-least-privilege]: /learn/principle-of-least-privilege
