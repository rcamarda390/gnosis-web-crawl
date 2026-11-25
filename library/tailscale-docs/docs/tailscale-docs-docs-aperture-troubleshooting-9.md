---
title: "Troubleshooting Aperture: HTTP connector returns 403 Forbidden"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Troubleshooting Aperture: HTTP connector returns 403 Forbidden."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting-8.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-troubleshooting-10.md
---

# Troubleshooting Aperture

> Source: https://tailscale.com/docs/aperture/troubleshooting.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting Aperture: HTTP connector returns 403 Forbidden.

## HTTP connector returns 403 Forbidden

An HTTP connector request fails if the caller has no connectors grant for <connector-id>/proxy. The response depends on the caller:

* An admin, or a caller with another grant on the connector: 403 Forbidden with access denied.
* Other callers: 404 with connector not found. This response does not reveal whether the connector exists.

Two other problems cause similar errors:

* The request does not reach Aperture: Check tailnet access.
* The upstream application returns the 403: Check the permissions in that application. An Aperture grant does not fix this error.

If the caller has no proxy grant, ask an admin to add a connectors grant for the intended callers. The following example grants proxy access to the github connector:

```json
{
  "grants": [
    {
      "src": ["*"],
      "app": {
        "tailscale.com/cap/aperture": [
          {"connectors": ["github/proxy"]}
        ]
      }
    }
  ]
}
```

Replace github with the connector ID, and change src to match the intended callers. Callers also need a grant that assigns a role. Without a role, they receive access denied: no role granted.

This grant permits only requests to the /v1/connectors/<connector-id>/ proxy path. A <connector-id>/** grant permits all current and future categories of the connector. For grant patterns, refer to the [connectors reference][docs-aperture-connectors-reference]. To verify access, refer to [get started with connectors][docs-connectors-get-started].

## Tools from per-user OAuth connector do not appear

Each user has a separate authorization and a separate tool list for a per-user oauth2_authorization_code or oauth2_dcr connector. If a user's tools do not appear, open the connector under Connectors in Aperture Chat. The connector's state shows the next action:

* Connect: The user selects Connect and gives consent. After consent, Aperture runs tool discovery, which can fail or time out.
* Ready, but tools are missing: The user selects the connector, then selects Refresh tools.
  * If the refresh fails, ask an admin to check that the upstream is reachable.
  * If the tools are still missing after a refresh, ask an admin to check that the user's grants permit <connector-id>/tools/<tool-name>.
* Reconnect or Needs reconnect: The user selects Reconnect and gives consent again. If the user must reconnect after each access token expires, ask an admin to check the provider's offline-access settings.
* Temporarily unavailable: Aperture cannot read the authorization state. The user reloads the page later and does not reconnect.

A full tool list does not prove that tool calls work. To verify, try a permitted tool call. For the user procedure, refer to [use a connector][docs-connectors-use]. For status meanings, refer to [connector statuses][docs-aperture-connector-statuses].
