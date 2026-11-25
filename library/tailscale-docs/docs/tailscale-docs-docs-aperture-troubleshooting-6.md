---
title: "Troubleshooting Aperture: Connector validation errors (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Troubleshooting Aperture: Connector validation errors (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting-5.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting-7.md
---

# Troubleshooting Aperture

> Source: https://tailscale.com/docs/aperture/troubleshooting.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting Aperture: Connector validation errors (cont. 1).

## Connector validation errors (cont. 1)

| Error                | Cause                                                                                                                                                                                                                                                      |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Invalid connector ID | The connector ID, which is the key under connectors.servers, must match [a-zA-Z][a-zA-Z0-9]*. The ID starts with a letter and contains only letters and digits.                                                                                        |
| Protocol required    | Each connector must set "protocol": "mcp" or "protocol": "http".                                                                                                                                                                                       |
| Reserved ID          | You cannot use tailscale, internal, or the ID of a system connector, such as aperture.                                                                                                                                                               |
| Duplicate ID         | A connector ID must be unique across mcp.servers and connectors.servers.                                                                                                                                                                               |
| Missing auth fields  | A bearer_token auth block requires secret. An oauth2_authorization_code auth block requires client_id, auth_url, and token_url. The client_secret field is optional for public clients that use only Proof Key for Code Exchange (PKCE). |

## Connector validation errors (cont. 2)

To fix these errors, correct the connector definition and save again. For the full schema, refer to the [connectors configuration reference][docs-aperture-connectors-config].

## OAuth 2.0 authorization fails

An OAuth 2.0 authorization can fail during consent, at the callback, or during token exchange. The page that the user sees depends on where the failure happens:

* The provider rejects the request: The page shows the provider's error code and description.
* The user declines consent: The page reports that the user canceled authorization.
* Aperture rejects the callback or token exchange: The page shows Authorization failed. Only the Aperture server logs show the cause.

The following table lists the causes that Aperture logs and the next action for each:
