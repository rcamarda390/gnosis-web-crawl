---
title: "OAuth clients: Generating long-lived auth keys"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/oauth-clients.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use OAuth clients: Generating long-lived auth keys."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-oauth-clients.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-oauth-clients-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-oauth-clients-4.md
---

# OAuth clients

> Source: https://tailscale.com/docs/features/oauth-clients.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use OAuth clients: Generating long-lived auth keys.

## Generating long-lived auth keys

You cannot generate long-lived [auth keys][docs-auth-keys], because they expire after 90 days, or, for one-off keys, as soon as you use them.

Instead of a long-lived auth key, you can generate an OAuth client with the auth_keys scope. Use the OAuth client to generate new auth keys as needed, by making a POST request to the [/api/v2/tailnet/{tailnet}/keys][co-api-update-device-key] API method. When you create an OAuth client with the scope auth_keys, you must select one or more [tags][docs-tags], which can be any tag or set of tags in your tailnet. You must also specify these tags in the API call.

For example, to assign your device a specific tag, such as tag:server, create an OAuth client with tag:server. When you create the auth key, specify tag:server as the tag for the auth key.

Alternatively, if you need an OAuth client that supports more than one tag, set up [tag ownership][docs-tags-ownership]. For example, to tag some devices with tag:server and others with tag:database:

1. Set up a tag owner tag:terraform-tag-owner for both tag:server and tag:database:

   ```json
   {
     "tagOwners": {
       "tag:terraform-tag-owner": ["<your-email-address>"],
       "tag:server": ["tag:terraform-tag-owner"],
       "tag:database": ["tag:terraform-tag-owner"],
     },
   }
   ```

2. Create an OAuth client with tag tag:terraform-tag-owner.

3. Create an auth key from that OAuth client, and specify either tag:server or tag:database as the tag for the auth key.

## Shorthand notation for tailnet ID

When you use an access token to make an API call, you can optionally use the value - as the [tailnet ID][docs-tailnet-name-tailnet-id]. You can find your tailnet ID in the [General](https://console.tailscale.com/admin/settings/general) page of the admin console. You do not need to specify the tailnet ID.

For example, this command:

```shell
curl -u $ACCESS_TOKEN: "https://api.tailscale.com/api/v2/tailnet/example.com/devices"
```

is equivalent to:

```shell
curl -u $ACCESS_TOKEN: "https://api.tailscale.com/api/v2/tailnet/-/devices"
```

as long as the access token is owned by the example.com tailnet.

You can also include the access token in the request header by using the -H option:

```shell
curl -H "Authorization: Bearer $ACCESS_TOKEN" "https://api.tailscale.com/api/v2/tailnet/-/devices"
```

## Register new nodes using OAuth credentials

You can use an OAuth secret directly in [tailscale up][docs-tailscale-up] to register a new node:

```shell
tailscale up --auth-key=${OAUTH_CLIENT_SECRET} --advertise-tags=tag:ci
```

The OAuth client must have the auth_keys scope. When you [create a client][ar-setting-up-an-oauth-client] with the auth_keys scope, you assign one or more [tags][docs-tags] for the scope. You must pass in one or more of those tags to the --advertise-tags flag.

> Note:
>
> Devices registered with OAuth client credentials are tag-owned. To provision devices that instead carry the identity of an individual user, refer to [device provisioning with OAuth apps][docs-device-provisioning].

The --auth-key flag can accept additional URL-style parameters when used with OAuth secrets:

```shell
tailscale up --auth-key='${OAUTH_CLIENT_SECRET}?ephemeral=false&preauthorized=true' --advertise-tags=tag:ci
```

The available parameters are:

* ephemeral: register as an [ephemeral node][docs-ephemeral-nodes] (defaults to true)
* preauthorized: skip manual [device approval][docs-device-approval] (defaults to false)
* baseURL: base URL for the Tailscale API (defaults to https://api.tailscale.com)
