---
title: "Workload identity federation: Debugging token exchange errors"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/workload-identity-federation.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Workload identity federation: Debugging token exchange errors."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-workload-identity-federation.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-workload-identity-federation-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-workload-identity-federation-5.md
---

# Workload identity federation

> Source: https://tailscale.com/docs/features/workload-identity-federation.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workload identity federation: Debugging token exchange errors.

## Debugging token exchange errors

The latest token exchange error details for a federated identity can be found in the admin console.

1. Open the [Trust credentials](https://console.tailscale.com/admin/settings/trust-credentials) page of the admin console.

2. Use the Search and optionally the Filters functionality to find the federated identity you are interested in.

   * Searching by tag may be useful.
   * Setting the Filters value to Client type and selecting OIDC may also be useful.

3. Select the  menu and select View or Edit.

Information about the error will be present on this page, with specific guidance varying depending on the type of error.

Errors will only be cleared once a token exchange has succeeded for the federated identity.

#### API error responses

Errors returned from the token exchange API endpoint will not have specific debugging information directly in the error message.

This is done to prevent leaking information to potential bad actors as they could otherwise attempt to reverse engineer your federated identity's configuration from error messages if they know its client ID.

Error messages will instead contain a direct link to the federated identity within the admin console in a message of the form:

```json
{ "message": "Unauthorized. Visit [link to admin console] for details" }
```

Information about the error will be present on this page, with specific guidance varying depending on the type of error.

Errors will only be cleared once a token exchange has succeeded for the federated identity.

## Register new nodes using workload identity

> Note:
>
> A device must run Tailscale v1.90.1 or later to have the --client-id and --id-token flags.

You can use a client ID and OIDC token directly in [tailscale up][docs-tailscale-up] to register a new node:

```shell
tailscale up --client-id=${CLIENT_ID} --id-token=${IDENTITY_TOKEN} --advertise-tags=tag:ci
```

The tailscale up command expects the client-id to be the Client ID used to generate auth keys with workload identity federation. Access the admin console to [retrieve the Client ID][ar-retrieve-the-client-id-in-the-admin-console].

The command also expects the id-token to be the ID token from the identity provider to exchange with the coordination server for workload federation. This value is the signed OIDC JWT and not a short-lived API token.

The workload identity credential must have the auth_keys scope and the [tags][docs-tags] passed to --advertise-tags must match the tags you selected when you [configured the federated identity][ar-set-up].

The --client-id flag can accept additional URL-style parameters:

```shell
tailscale up --client-id='${CLIENT_ID}?ephemeral=false&preauthorized=true' --id-token=${IDENTITY_TOKEN} --advertise-tags=tag:ci
```

The available parameters are:

* ephemeral: register as an [ephemeral node][docs-ephemeral-nodes] (defaults to true)
* preauthorized: skip manual [device approval][docs-device-approval] (defaults to false)
