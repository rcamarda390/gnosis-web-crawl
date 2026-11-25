---
title: "Client-side netmap caching"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/client-side-netmap-caching.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Client-side netmap caching."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-client-side-netmap-caching-2.md
---

# Client-side netmap caching

> Source: https://tailscale.com/docs/reference/client-side-netmap-caching.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Client-side netmap caching.

Last validated Sep 1, 2026

> Note:
>
> Client-side netmap caching is available for Tailscale clients version 1.104 and later.

Client-side network map caching, or "netmap caching," lets nodes start or resume communication with peers when they temporarily cannot reach the Tailscale control plane, which provides the network state and peer information nodes need to connect. This scenario can occur for various reasons, including control plane downtime or an intermediary network explicitly blocking the control plane servers.

Network map caching can also reduce startup and profile-switching time.

> Warning:
>
> Client-side netmap caching does not guarantee that nodes can communicate using a cached network state. It is not intended for long-term operation without access to the control plane because the cached state can become stale or invalid over time.

## Cache life cycle

A network map informs a node of its peers and how to connect to them. Without client-side netmap caching, clients can only get a netmap directly from the control plane. If the control plane is unreachable, an offline client is unable to connect to other nodes in the tailnet.

* Cache initialization: When client-side netmap caching is first enabled, the client initializes the cache with the current network map from the control plane.
* Cache loading: When the client starts up or switches profiles, it loads an available cached network map and transitions immediately into a running state.
* Cache refresh: After starting up from a cached network map, the client continues trying to contact to the control plane. Once reconnected, it updates the cache whenever the network map changes.
* Cache validity: Cache validity is affected by node key expiry. If the node key for a peer expires, that key is no longer valid and the client will be unable to communicate with that peer. If the key for the node itself expires, it will no longer be able to communicate with other nodes in the tailnet, even if their cached keys are valid. Expired keys must be updated from the control plane for communication to resume.
* Cache reset: There are two common scenarios where a cached netmap is cleared:
  * Deleting the user profile from the client.
  * Logging out of the tailnet.

## Enable client-side netmap caching

> Warning:
>
> Currently, client-side netmap caching is opt-in. Nodes use the feature only when they are granted the cache-network-maps node attribute.

To enable client-side netmap caching, grant the [cache-network-maps node attribute][docs-policy-file-attr] to the applicable nodes in your [tailnet policy file][docs-tailnet-policy-file].

The following example enables netmap caching for all nodes managed by tailnet members (autogroup:member) and all tagged nodes (autogroup:tagged):

```json
"nodeAttrs": [
    {
       "target": ["autogroup:member", "autogroup:tagged"],
       "attr":   ["cache-network-maps"],
    },
],
```

> Note:
>
> Client-side netmap caching is not supported for all node types. Refer to [node type limitations][ar-node-type-limitations] for more information.

### Verify client-side netmap caching is enabled

Combine tailscale status with the jq tool and filter for the cache-network-maps node attribute to verify that it is present (true):

```shell
tailscale status --json | jq '.Self.CapMap|has("cache-network-maps")'
```

Refer to the [Tailscale CLI reference][docs-tailscale-cli-status] for more information about this command.
