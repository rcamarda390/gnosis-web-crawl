---
title: "Troubleshooting Aperture: Refresh token failure"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Troubleshooting Aperture: Refresh token failure."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting-9.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting-11.md
---

# Troubleshooting Aperture

> Source: https://tailscale.com/docs/aperture/troubleshooting.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting Aperture: Refresh token failure.

## Refresh token failure

If a per-user OAuth connector stops working, check its status in Aperture Chat before you reconnect.

Ready means that the authorization is usable. Aperture has a stored credential, and no token refresh has failed in a way that requires new consent. A tool call can still fail because of an upstream outage, a timeout, or a rate limit. In this case, check the upstream and try again. Do not disconnect.

Reconnect or Needs reconnect means that one of these conditions occurred:

* The access token expired, and no refresh token exists.
* A token refresh failed and requires new consent. For example, the provider revoked the refresh token.

Common causes include the OAuth 2.0 provider revoking the refresh token due to inactivity, the user revoking access from the provider's account settings, or the provider's refresh token lifetime expiring.

To fix this, the user selects Reconnect and gives consent again. For the steps, refer to [reconnect when tools stop working][docs-connectors-use-reconnect]. A temporary refresh failure, such as a timeout, does not change the connector's status and does not require the user to reconnect.

An authorization without a refresh token stays Ready until shortly before its access token expires. If the user must reconnect after each access token expires, ask an admin to check the provider's offline-access settings and the connector settings. For Google, auth_params must include "access_type": "offline". For more information, refer to [set up a per-user OAuth 2.0 connector][docs-per-user-oauth2-connector].

## Missing MCP tools or resources due to connector ID naming

If MCP tools or resources disappear even though the grants match, ask an Aperture admin to check the connector ID. Aperture loads legacy mcp.servers IDs that contain underscores or hyphens. However, it rejects every configuration save while such an ID exists.

Missing grants can cause the same symptoms. These characters can make Aperture check the wrong connector ID:

* Tools: Aperture names tools <connector-id>_<tool-name> and splits the name at the first underscore. An underscore in the ID can remove tools from tools/list without an error. A tools/call request can return the JSON-RPC error Invalid params with unknown tool. A hyphen does not affect tools.
* Resources: Aperture names resource URIs <connector-id>-<resource-uri> and splits the URI at the first hyphen. A hyphen in the ID can remove resources from resources/list without an error. A resources/read request can return unknown resource. Resource template grants can also fail. An underscore does not affect resources.

To fix an invalid ID, an admin does the following in one configuration save:

1. Add an entry under connectors.servers with an ID that matches [a-zA-Z][a-zA-Z0-9]*.
2. Remove the legacy mcp.servers entry.
3. Update the grants that use the old ID.
4. Rewrite legacy mcp_resources grants that use URIs as <new-id>/resources/<resource-name> patterns.

After the save, the admin does the following:

1. Update client references to the new names.
2. Reconnect the clients.
3. List tools and resources to verify that the new names appear under the updated grants.
4. Try a permitted call.

For more information about the migration, refer to the [connectors reference][docs-aperture-connectors-reference].

## Related

These references provide more detail about the interfaces and settings used in troubleshooting:

* [Aperture by Tailscale documentation][docs-aperture]
* [Aperture configuration reference][docs-aperture-configuration]
* [Supported providers and clients][docs-provider-compatibility]
* [Connectors feature guide][docs-aperture-connectors]
* [Connectors configuration reference][docs-aperture-connectors-config]
* [Chat interface reference][docs-chat]
* [Admin dashboard reference][docs-admin-console]
