---
title: "Troubleshooting Aperture: OAuth 2.0 authorization fails (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Troubleshooting Aperture: OAuth 2.0 authorization fails (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting-6.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting-8.md
---

# Troubleshooting Aperture

> Source: https://tailscale.com/docs/aperture/troubleshooting.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting Aperture: OAuth 2.0 authorization fails (cont. 1).

## OAuth 2.0 authorization fails (cont. 1)

| Cause                                                                                        | Next action                                                                                                                                                  |
| -------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| The consent screen was open for more than 15 minutes, or Aperture restarted during the flow. | The user selects Connect again and finishes within 15 minutes.                                                                                           |
| A different user started the flow.                                                           | The user selects Connect again and finishes with the same tailnet identity.                                                                              |
| The callback arrived for a different connector than the one that started the flow.           | An admin checks that the provider's redirect URI is the callback URL of this connector. Then the user starts a new flow.                                     |
| The token exchange failed.                                                                   | An admin compares client_id, client_secret if it is set, and token_url with the provider's OAuth application. Then the user selects Connect again. |
| The provider redirected without a code or state parameter.                               | An admin checks the provider's redirect URI and response type. Then the user selects Connect again.                                                      |

If the provider rejects consent, the page shows the provider's error code. An admin uses this code to check auth_url, the scopes, and the required auth_params against the provider's OAuth application.

## OAuth 2.0 authorization fails (cont. 2)

The callback URL that the provider must use depends on the connector:

* Default: https://<aperture-hostname>/aperture/auth/<connector-id>/callback.
* oauth2_dcr connectors: The [shared DCR callback][docs-aperture-connectors-reference-dcr].
* Connectors that set auth.redirect_uri: The configured redirect_uri.

If the provider does not issue a refresh token, the first authorization works, but the user must reconnect when the access token expires. For Google, an admin sets "access_type": "offline" in auth_params before the user reconnects. For provider setup, refer to [set up a per-user OAuth 2.0 connector][docs-per-user-oauth2-connector].

## HTTP connector returns unexpected errors

If an HTTP connector returns errors that your application did not cause, check how Aperture handles proxy requests. Aperture passes the upstream's HTTP error responses to the client without changes. The following table lists the errors that Aperture creates itself:
