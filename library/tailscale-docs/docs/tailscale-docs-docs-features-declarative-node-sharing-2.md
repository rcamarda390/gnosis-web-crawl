---
title: "Declarative node sharing: Configure declarative node sharing"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/declarative-node-sharing.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Declarative node sharing: Configure declarative node sharing."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-declarative-node-sharing.md
---

# Declarative node sharing

> Source: https://tailscale.com/docs/features/declarative-node-sharing.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Declarative node sharing: Configure declarative node sharing.

## Configure declarative node sharing

Both tailnets must update their tailnet policy files.

### Configure the receiving tailnet

In the receiving tailnet, first define the sharing tailnet in the externalTailnets section of its policy, then explicitly allow that tailnet to reference selected local groups or tags.

For example:

```json
{
  "externalTailnets": {
    "<tailnet-alias>": {
      "externalID": "<sharing-tailnet-id>",
      "allowIncomingConnections": false,
      "allowExternalReferencesTo": [
        "group:<group-name>"
      ]
    }
  },

  "groups": {
    "group:<group-name>": [
      "<user-1>",
      "<user-2>"
    ]
  }
}
```

allowExternalReferencesTo controls the list of local groups or tags the external tailnet can reference in its policy.

### Configure the sharing tailnet

In the sharing tailnet, define the receiving tailnet in its own externalTailnets section:

```json
{
  "externalTailnets": {
    "<tailnet-alias>": {
      "externalID": "<receiving-tailnet-id>",
      "allowIncomingConnections": true,
    }
  }
}
```

allowIncomingConnections must be set to true, indicating that the sharing tailnet accepts incoming traffic from this tailnet.
The sharing tailnet can then create a grant that specifies which groups/tags in the external tailnet can access a local resource.

For example:

```json
{
  "grants": [
    {
      "src": [
        "group://<tailnet-alias>/<group-name>"
      ],
      "dst": [
        "<resource>"
      ],
      "ip": [
        "*"
      ]
    }
  ]
}
```

External groups use the following syntax:

```
group://<tailnet-alias>/<group-name>
```

External tagged devices use:

```
tag://<tailnet-alias>/<tag-name>
```

Use the external group or tag as the src of the grant. The dst specifies the resource in the sharing tailnet that it can access.
If a group or tag is referenced that the receiving tailnet has not included in its allowExternalReferencesTo list, the grant rule will be ignored.

## Connect to a shared resource

After both tailnets have updated their tailnet policy files, permitted users and devices can connect directly to the shared resource. Use either:

* The resource's Tailscale IP address.
* Its fully qualified [MagicDNS][docs-magicdns] name, such as machine.example.ts.net.

You must use the fully qualified MagicDNS name when you connect across tailnets. A short MagicDNS name such as machine is not sufficient.

There is no individual invitation or share-acceptance step.

## Declarative sharing versus link-based node sharing

Declarative node sharing is designed for ongoing sharing relationships between trusted tailnets. Administrators define access through policy, and both tailnets explicitly opt in to the relationship.

Link-based node sharing is designed for sharing an individual machine with an individual Tailscale user outside your tailnet. The administrator creates a share and the recipient accepts it.

You can continue to use both methods. Declarative sharing does not change or replace existing link-based shares.

## Limitations

* [Tailnet services][docs-tailnet-services] and [exit nodes][docs-exit-nodes] are not currently supported to be shared.
* Nodes shared using declarative node sharing do not advertise subnets from [subnet routers][docs-subnet-routers] to the other tailnet.

### Usage limitations

The following usage limits apply while declarative node sharing is in alpha:

* You can share with up to three other tailnets. Your policy's externalTailnets section can include up to three tailnet definitions.
* Each tailnet can have up to 500 nodes. Sharing grants between tailnets where at least one tailnet exceeds 500 nodes will be dropped.

[ar-sharing-limitations]: #limitations

[docs-grants]: /docs/reference/syntax/grants

[docs-magicdns]: /docs/features/magicdns

[docs-sharing]: /docs/features/sharing#share-using-a-link

[docs-tags]: /docs/features/tags

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[docs-tailnet-services]: /docs/features/tailscale-services

[docs-subnet-routers]: /docs/features/subnet-routers

[docs-exit-nodes]: /docs/features/exit-nodes
