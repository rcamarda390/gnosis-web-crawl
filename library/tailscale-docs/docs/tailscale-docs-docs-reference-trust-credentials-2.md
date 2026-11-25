---
title: "Trust credentials: Scopes (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/trust-credentials.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Trust credentials: Scopes (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-trust-credentials.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-trust-credentials-3.md
---

# Trust credentials

> Source: https://tailscale.com/docs/reference/trust-credentials.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Trust credentials: Scopes (cont. 1).

## Scopes (cont. 1)

All endpoints, even endpoints which did not exist when the credential was initially authorized.
GET, DELETE /api/v2/tailnet/{tailnet}/keys/{keyId} (for any key, not just itself)

dns:read

The credential has access to read DNS settings.

GET /api/v2/tailnet/{tailnet}/dns/nameservers
GET /api/v2/tailnet/{tailnet}/dns/preferences
GET /api/v2/tailnet/{tailnet}/dns/searchpaths
GET /api/v2/tailnet/{tailnet}/dns/split-dns

dns

The credential has access to read or modify DNS settings.

Endpoints from dns:read

POST /api/v2/tailnet/{tailnet}/dns/nameservers
POST /api/v2/tailnet/{tailnet}/dns/preferences
POST /api/v2/tailnet/{tailnet}/dns/searchpaths
PATCH, PUT /api/v2/tailnet/{tailnet}/dns/split-dns

policy\_file:read

The credential has access to read and validate the tailnet policy file.
devices:posture\_attributes:read and devices:core:read are required when using this scope.

GET /api/v2/tailnet/{tailnet}/acl
POST /api/v2/tailnet/{tailnet}/acl/preview
POST /api/v2/tailnet/{tailnet}/acl/validate
GET /api/v2/tailnet/{tailnet}/settings (for policy management only)

policy\_file

The credential has access to read, validate, and modify the tailnet policy file.
devices:posture\_attributes and devices:core:read are required when using this scope.

Endpoints from policy\_file:read

POST /api/v2/tailnet/{tailnet}/acl
PATCH /api/v2/tailnet/{tailnet}/settings (for policy management only)

users:read

The credential has access to read user information.

GET /api/v2/tailnet/{tailnet}/users
GET /api/v2/users/{userId}

users

The credential has access to read user information, modify user roles, and handle user approval, suspension, deletion, and restoration.

Endpoints from users:read

POST /api/v2/users/{userId}/role
POST /api/v2/users/{userId}/approve
POST /api/v2/users/{userId}/suspend
POST /api/v2/users/{userId}/restore
POST /api/v2/users/{userId}/delete

tailnets:read

The credential has access to read the list of tailnets in the organization.

## Scopes (cont. 2)

GET /api/v2/organizations/{organization}/tailnets

tailnets

The credential has access to read the list of tailnets in the organization or create API-only tailnets.

Endpoints from tailnets:read

POST /api/v2/organizations/{organization}/tailnets

services:read

The credential has access to read services and their properties.

GET /api/v2/tailnet/{tailnet}/services
GET /api/v2/tailnet/{tailnet}/services/{serviceName}

services

The credential has access to read or modify services and their properties.
devices:core is required for the device endpoints.

Endpoints from services:read

PUT, DELETE /api/v2/tailnet/{tailnet}/services/{serviceName}
GET /api/v2/tailnet/{tailnet}/services/{serviceName}/devices
GET, POST /api/v2/tailnet/{tailnet}/services/{serviceName}/device/{deviceId}/approved

oauth\_apps:read

The credential has access to read OAuth applications.

GET /api/v2/tailnet/{tailnet}/oauth-apps
GET /api/v2/tailnet/{tailnet}/oauth-apps/{appId}

oauth\_apps

The credential has access to read or modify OAuth applications.
devices:posture\_attributes is required when creating an OAuth application with allowed node attributes.

Endpoints from oauth\_apps:read

POST /api/v2/tailnet/{tailnet}/oauth-apps
PUT, DELETE /api/v2/tailnet/{tailnet}/oauth-apps/{appId}

devices:core:read

The credential has access to read devices in the tailnet.

GET /api/v2/tailnet/{tailnet}/devices
GET /api/v2/device/{deviceId}

devices:core

The credential has access to read the list of all devices in the tailnet, authorize or remove machines, and manipulate tags on devices.
You must select one or more tags when you create a credential with the devices:core scope.
Auth keys created with this credential must have those exact tags, or tags owned by the credential's tags.

Endpoints from devices:core:read
