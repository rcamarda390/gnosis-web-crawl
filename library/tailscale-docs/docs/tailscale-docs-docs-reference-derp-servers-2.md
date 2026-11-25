---
title: "DERP servers: Custom DERP servers"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/derp-servers.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use DERP servers: Custom DERP servers."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-derp-servers.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-derp-servers-3.md
---

# DERP servers

> Source: https://tailscale.com/docs/reference/derp-servers.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DERP servers: Custom DERP servers.

## Custom DERP servers

In most cases, there's no need to run a [custom DERP server][docs-custom-derp-servers]. DERP servers only serve as the connective tissue between devices in your tailnet (with no visibility into the data exchanged between devices).

If you frequently encounter DERP relayed connections, and they don't meet your performance requirements, it's usually better to set up [peer relays][docs-peer-relays] instead of a custom DERP server. Peer relays:

* Offer lower latency and better performance than DERP servers because they run within your own network or infrastructure.
* Don't incur additional costs associated with egress data transfer through DERP servers (for cloud environments).
* Avoid the overhead and limitations of maintaining custom DERP servers.

That said, there are some rare cases in which it might make sense to run a custom DERP server. To do so, you must build, deploy, and update the [cmd/derper][xt-github-derper] binary. Refer to the [custom DERP server][docs-custom-derp-servers] documentation for more information.

> Warning:
>
> Running your own DERP servers is an advanced operation that requires significant resources on your part to set up and maintain. Additionally, running custom DERP servers have the following caveats:
>
> * Custom DERP servers don't support device sharing or other cross-tailnet features.
> * Custom DERP servers, just like normal DERP servers, have no visibility of the data exchanged between devices because they're encrypted. As a result, DERP servers aren't helpful for network-level debugging.
> * Custom DERP servers won't benefit from some optimizations from the Tailscale control plane.

## Customize your DERP map

You can customize the DERP map that Tailscale uses for your tailnet. To do so, add a derpMap object to your tailnet policy file. In the derpMap object, you can explicitly disable using a DERP region by setting its RegionID to null. For example, to disable using DERP servers in the New York DERP region (which has the RegionID:1), add the following to your tailnet policy file.

```json
{
  // ... other parts of the tailnet policy file
  "derpMap": {
    "regions": {
      "1": null,
    },
  },
}
```

If you don't know the RegionID of a DERP region, you can retrieve the official Tailscale DERP map, which includes region IDs, from https://controlplane.tailscale.com/derpmap/default. You can visit this URL in a web browser or a curl command.

```shell
curl https://controlplane.tailscale.com/derpmap/default
```

If you have [jq][xt-jq] installed, you can use the following command to list Tailscale's default DERP regions and their IDs:

```shell
curl --silent https://controlplane.tailscale.com/derpmap/default | jq -r '.Regions[] | "\(.RegionID) \(.RegionName)"'
```

> Tip:
>
> Contact Tailscale Sales to restrict your tailnet to US-only DERP servers for compliance purposes.

## DERP packets

DERP servers relay two types of packets: DISCO packets and encrypted WireGuard packets. Tailscale DERP servers primarily use the DISCO protocol to send discovery messages (DISCO packets) to tailnet devices before establishing a direct connection between two tailnet devices. However, when two devices use a DERP server as a fallback connection method, the DERP server relays encrypted WireGuard packets between the two devices.
