---
title: "Route selection: Use the API"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/route-selection.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Route selection: Use the API."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-route-selection.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-route-selection-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-route-selection-4.md
---

# Route selection

> Source: https://tailscale.com/docs/features/route-selection.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route selection: Use the API.

## Use the API

Use the [tailnet settings API][co-api-tailnet-settings] to read or change routeSelection. With scoped credentials, use feature_settings:read to read the setting or feature_settings to change it. The write scope includes read access. Refer to [API authentication][docs-api-authentication] and [credential scopes][docs-credential-scopes].

The examples use ACCESS_TOKEN for a credential with the required scope and TAILNET_ID for your [tailnet ID][docs-tailnet-id]. Read the current setting:

```shell
curl --fail-with-body \
  --header "Authorization: Bearer $ACCESS_TOKEN" \
  "https://api.tailscale.com/api/v2/tailnet/$TAILNET_ID/settings"
```

Set routeSelection to one of these values:

| Option                                   | API value                   |
| ---------------------------------------- | --------------------------- |
| active-passive failover                  | active-passive-failover   |
| regional routing                         | regional-routing          |
| regional routing with in-region failover | regional-routing-failover |
| MagicRoute                               | magicroute                |

The API has the same plan and support requirements. To select MagicRoute:

```shell
curl --fail-with-body \
  --request PATCH \
  --header "Authorization: Bearer $ACCESS_TOKEN" \
  --header "Content-Type: application/json" \
  --data '{"routeSelection":"magicroute"}' \
  "https://api.tailscale.com/api/v2/tailnet/$TAILNET_ID/settings"
```

Repeat the GET request and confirm that routeSelection is magicroute. Then [check routing from your clients][ar-verify].

The API rejects PATCH requests containing both regionalRoutingOn and routeSelection. Send only one of these fields.

## Use the API (cont. 1)

The legacy regionalRoutingOn field is true only for regional routing and false for all other options. Writing true selects regional routing. Writing false selects active-passive failover. Automation that writes this field can overwrite your selection. Use routeSelection to distinguish and configure all four options.

## Verify route selection

After confirming the saved setting, test new requests from clients in different locations:

* Subnet routers: Send network traffic from a client that accepts subnet routes to a destination in the advertised subnet.
* App connectors: Resolve the app's configured domain and request the app from a client that accepts its routes.
* Recommended exit nodes: [Choose a recommendation][docs-recommended-exit-nodes], then check the client's active exit node and test internet access. To test MagicRoute recommendations, use a client running Tailscale v1.86.0 or later.

For subnet routers and app connectors, run [tailscale status][docs-tailscale-cli-status] on the client while making requests:

```shell
tailscale status
```

Compare the candidate connectors' active status and tx and rx byte counts between requests. These show peer activity, which can include unrelated traffic. They do not by themselves identify which connector routes a particular destination.

To inspect the client's route assignments, run:

```shell
tailscale status --json
```

In the Peer entries, find the longest prefix in PrimaryRoutes that contains the destination IP address. That peer is the client's primary router for that prefix. For an app connector, use the destination IP address returned by DNS.

If requests fail, check route approvals, client route acceptance, and access controls. Refer to [Route injection][docs-route-injection] or [app connector setup][docs-app-connector-setup] for troubleshooting.

[ar-verify]: #verify-route-selection

[co-api-tailnet-settings]: /api#tag/tailnetsettings

[co-support]: /contact/support

[docs-api-authentication]: /docs/reference/tailscale-api#authentication

[docs-app-connector-ha]: /docs/how-to/set-up-high-availability#app-connector-high-availability

[docs-app-connector-setup]: /docs/features/app-connectors/how-to/setup

[docs-app-connectors]: /docs/features/app-connectors

[docs-app-connectors-best-practices]: /docs/reference/best-practices/app-connectors
