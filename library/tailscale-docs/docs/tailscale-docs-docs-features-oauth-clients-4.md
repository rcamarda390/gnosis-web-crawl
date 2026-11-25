---
title: "OAuth clients: get-authkey utility"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/oauth-clients.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use OAuth clients: get-authkey utility."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-oauth-clients.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-oauth-clients-3.md
---

# OAuth clients

> Source: https://tailscale.com/docs/features/oauth-clients.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use OAuth clients: get-authkey utility.

## get-authkey utility

The get-authkey utility returns a new auth key to stdout, based on environment variables that contain values for your OAuth client ID and secret. Use get-authkey to generate auth keys for scripts or other automation.

All auth keys created from an OAuth client must use [tags][docs-tags]. You can optionally pass in arguments to get-authkey to specify whether the [key type][docs-auth-keys-types] is ephemeral, reusable, and/or pre-authorized.

> Warning:
>
> get-authkey requires Go 1.23 or later.

To build and run get-authkey directly:

1. Set the following environment variables:

   * TS_API_CLIENT_ID: The OAuth client ID for your tailnet.
   * TS_API_CLIENT_SECRET: The OAuth client secret for your tailnet.

   ```shell
   export TS_API_CLIENT_ID=<clientID> TS_API_CLIENT_SECRET=<secret>
   ```

2. Run:

   ```shell
   go run tailscale.com/cmd/get-authkey@latest -tags tag:development
   ```

You can pass in the following parameters:

* -tags: Required. Apply the comma-separated list of tags to the auth key.
* -reusable (Optional): Allocate a reusable auth key. If not set, defaults to false.
* -ephemeral (Optional): Allocate an ephemeral auth key. If not set, defaults to false.
* -preauth (Optional): Allocate the auth key as pre-authorized. If not set, defaults to true.

For example:

```shell
go run tailscale.com/cmd/get-authkey@latest -reusable -tags tag:development
```

As an alternative, you can download the get-authkey source code and run it from a local repository:

1. Clone the [tailscale/tailscale][xt-gh-tailscale-repo] repository.
2. Open a command prompt and change directories to the root of the local tailscale/ folder.
3. Run get-authkey:

   ```shell
   go run ./cmd/get-authkey/main.go -tags tag:development
   ```

## Scopes

Information about our scopes has moved to the [trust credentials][docs-trust-credentials-scopes] topic.

## Legacy scopes

Information about our legacy scopes has moved to the [trust credentials][docs-trust-credentials-legacy-scopes] topic.

## Limitations

* OAuth clients must be owned by the tailnet, and not by an individual user.
* An OAuth access token expires after 1 hour. This time cannot be modified.

[ar-setting-up-an-oauth-client]: #setting-up-an-oauth-client

[ar-tailscale-oauth-token-endpoint]: #tailscale-oauth-token-endpoint

[co-api-update-device-key]: /api#tag/devices/POST/device/{deviceId}/key

[docs-api]: /docs/reference/tailscale-api

[docs-auth-keys-types]: /docs/features/access-control/auth-keys#types-of-auth-keys

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-device-approval]: /docs/features/access-control/device-management/device-approval

[docs-device-provisioning]: /docs/features/oauth-apps/device-provisioning

[docs-ephemeral-nodes]: /docs/features/ephemeral-nodes

[docs-tags-ownership]: /docs/features/tags#ownership

[docs-tags]: /docs/features/tags

[docs-tailnet-name-tailnet-id]: /docs/concepts/tailnet-name#tailnet-id

[docs-tailscale-up]: /docs/reference/tailscale-cli/up

[docs-trust-credentials-legacy-scopes]: /docs/reference/trust-credentials#legacy-scopes

[docs-trust-credentials-scopes]: /docs/reference/trust-credentials#scopes

[xt-gh-node-oauth]: https://github.com/ciaranj/node-oauth#oauth20

[xt-gh-oauth2-client-clientcredentials]: https://github.com/thephpleague/oauth2-client/blob/master/src/Grant/ClientCredentials.php

[xt-gh-tailscale-repo]: https://github.com/tailscale/tailscale

[xt-gitlab-oauth2]: https://gitlab.com/oauth-xx/oauth2/blob/main/lib/oauth2/strategy/client_credentials.rb

[xt-go-oauth2-credentials]: https://pkg.go.dev/golang.org/x/oauth2/clientcredentials

[xt-rfc-6749-4.4.2]: https://www.rfc-editor.org/rfc/rfc6749.html#section-4.4.2

[xt-rfc-6749-4.4.3]: https://www.rfc-editor.org/rfc/rfc6749.html#section-4.4.3

[xt-rfc-6749-4.4]: https://www.rfc-editor.org/rfc/rfc6749.html#section-4.4

[xt-rfc-6749]: https://www.rfc-editor.org/rfc/rfc6749.html

[xt-rust-auth]: https://docs.rs/oauth2/latest/oauth2/#client-credentials-grant
