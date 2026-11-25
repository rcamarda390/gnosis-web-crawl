---
title: "Node attributes vs. grant app capabilities"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/node-attributes-vs-app-capabilities.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Node attributes vs. grant app capabilities."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-node-attributes-vs-app-capabilities-2.md
---

# Node attributes vs. grant app capabilities

> Source: https://tailscale.com/docs/reference/node-attributes-vs-app-capabilities.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Node attributes vs. grant app capabilities.

Last validated Jun 24, 2026

Node attributes and grant app capabilities both attach additional capabilities to devices through the [tailnet policy file][docs-tailnet-policy-file]. They differ in what the capability attaches to: a node attribute attaches to a device, and a grant app capability attaches to a connection between two devices.

This topic explains that difference and how to decide where a capability belongs. It does not list every available attribute or capability. For those, refer to the [node attributes reference][docs-node-attributes] and the [application capabilities explanation][docs-grants-app-capabilities].

## Node attributes

The [nodeAttrs][docs-node-attributes] section of the tailnet policy file applies attributes to devices based on identity. Each entry names a target (the devices the attributes apply to, selected by tag, user, group, or *) and the attributes to apply. A node attribute has no source and no destination, so the device carries the attribute at all times.

```json
"nodeAttrs": [
  {
    "target": ["autogroup:member"],
    "attr":   ["funnel"],
  },
],
```

This grants every member's device the ability to use [Tailscale Funnel][docs-funnel]. Funnel is a property of the device: the device can either expose a service to the internet or it cannot, regardless of which other device is involved.

## Grant app capabilities

A [grant][docs-grants] defines which source devices (src) can reach which destination devices (dst). The [app field][docs-grants-app-capabilities] on a grant attaches application capabilities to that connection, so the capability applies only when a device in src accesses a device in dst.

```json
"grants": [
  {
    "src": ["tag:us-east-vpc"],
    "dst": ["tag:us-east-relays"],
    "app": {
      "tailscale.com/cap/relay": [],
    },
  },
],
```

This lets devices tagged tag:us-east-vpc use the devices tagged tag:us-east-relays as [peer relays][docs-peer-relay]. The capability describes a relationship between two sets of devices: changing the src or the dst changes which devices can relay through which.

## Application capabilities in both sections

The app map is not unique to grants. Node attributes carry device properties in two forms: the attr flags shown above, such as funnel, and a structured app field. Grants also accept an app field. The same application-capability format (<domainName>/<capabilityName> mapped to an array of configuration objects) can appear in either nodeAttrs or grants.

Whether a capability uses the app map does not determine where it belongs; placement does. For example, you configure an [app connector][docs-app-connectors] with the tailscale.com/app-connectors capability in nodeAttrs.app:

```json
"nodeAttrs": [
  {
    "target": ["tag:example-connector"],
    "app": {
      "tailscale.com/app-connectors": [
        {
          "name": "example-app",
          "connectors": ["tag:example-connector"],
          "domains": ["example.com"],
        },
      ],
    },
  },
],
```

An app connector reaches example.com on behalf of the tailnet regardless of which device sends traffic to it, so the capability describes the connector device and lives in nodeAttrs.app. Peer relay usage describes a relationship between devices, so it lives in grants[].app. The app map has the same shape in both sections; its placement records whether the capability is a device property or a connection property.
