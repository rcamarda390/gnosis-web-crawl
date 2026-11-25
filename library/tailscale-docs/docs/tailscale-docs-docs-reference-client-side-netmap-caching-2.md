---
title: "Client-side netmap caching: Disable client-side netmap caching"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/client-side-netmap-caching.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Client-side netmap caching: Disable client-side netmap caching."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-client-side-netmap-caching.md
---

# Client-side netmap caching

> Source: https://tailscale.com/docs/reference/client-side-netmap-caching.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Client-side netmap caching: Disable client-side netmap caching.

## Disable client-side netmap caching

> Warning:
>
> In the future, client-side netmap caching will become the default behavior and you will have the option to disable client-side caching with a new node attribute.
>
> It is not necessary to apply this new node attribute currently. This section is provided in advance to inform on upcoming planned changes in behavior.

Modify your [tailnet policy file][docs-tailnet-policy-file] to disable client-side netmap caching with [disable-cache-network-maps node attribute][docs-policy-file-attr].

The following rule targets all nodes tagged uncached.

```json
"nodeAttrs": [
    {
       "target": ["tag:uncached"],
       "attr":   ["disable-cache-network-maps"],
    },
],
```

> Note:
>
> If both cache-network-maps and disable-cache-network-maps are set, the disable attribute takes precedence.

### Verify client-side netmap caching is disabled

Combine tailscale status with the jq tool and filter for the cache-network-maps node attribute to verify that it is absent (false):

```shell
tailscale status --json | jq '.Self.CapMap|has("cache-network-maps")'
```

Refer to the [Tailscale CLI reference][docs-tailscale-cli-status] for more information about this command.

## Considerations

> Note:
>
> Client-side netmap caching is not supported for all node types. Refer to [node type limitations][ar-node-type-limitations] for more information.

Consider disabling netmap caching on durable connectors that do not frequently shut down or restart, to reduce disk activity and storage. These include app connectors, exit nodes, and subnet routers.

Also consider disabling netmap caching on small or embedded devices with expensive or limited storage, to avoid wear loading and write bandwidth concerns.

## Limitations

Client-side network map caching has the following limitations:

* Mobile clients are not yet supported.

### Node type limitations

Regardless of what the policy document says, client-side netmap caching is not available for:

* [ephemeral nodes][docs-ephemeral-nodes]

### New peers limitation

A client operating from a cached state cannot establish connections to new peers that join the tailnet after the cache was created, until the cache is updated from the control plane. Clients without control connectivity will have no information about newer nodes.

[ar-node-type-limitations]: #node-type-limitations

[docs-app-connectors]: /docs/features/app-connectors

[docs-custom-derps]: /docs/reference/derp-servers/custom-derp-servers

[docs-derps]: /docs/reference/derp-servers

[docs-ephemeral-nodes]: /docs/features/ephemeral-nodes

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-peer-relays]: /docs/features/peer-relay

[docs-policy-file-attr]: /docs/reference/syntax/policy-file#attr

[docs-subnet-routers]: /docs/features/subnet-routers

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[docs-tailscale-cli-status]: /docs/reference/tailscale-cli#status
