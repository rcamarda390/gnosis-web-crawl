---
title: "Tailscale Peer Relays: Prerequisites"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/peer-relay.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Peer Relays: Prerequisites."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-peer-relay.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-peer-relay-3.md
---

# Tailscale Peer Relays

> Source: https://tailscale.com/docs/features/peer-relay.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Peer Relays: Prerequisites.

## Prerequisites

Before you can use the peer relay feature, ensure you meet the minimum requirements for your Tailscale account and the devices you want to configure as peer relays:

### Account requirements

To use the peer relay feature, you must have:

* A Tailscale account with access to the tailnet where you want to set up peer relays.
* At least one device in the tailnet that meets the peer relay device requirements.
* An account with [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) permissions.

### Peer relay device requirements

A device must meet the following requirements to function as a peer relay:

* A device running a supported operating system. You can use any operating system other than iOS, Apple TV, or Android.
* Tailscale version 1.86 or later.
* Sufficient network bandwidth and low latency to effectively relay traffic for other devices.
* At least one configurable UDP port you can use for peer relay traffic. This port must be accessible from other devices in the tailnet. Refer to [security and access control][ar-security-and-access-control] for more information about configuring network settings.

### Other tailnet devices requirements

Devices in the tailnet that use peer relays must meet the following requirements:

* Access to the peer relay devices (through applicable [access control policies][docs-access-control]).
* Tailscale version 1.86 or later.
* Access to the UDP port configured for peer relay traffic on the peer relay devices.

There are no operating system restrictions for devices that use peer relays; they can run any supported Tailscale operating system, including iOS and Apple TV.

## Get started

Setting up peer relay functionality in a tailnet involves two primary steps. First, you need to configure a device to act as a peer relay. Then, you need to create a [grant policy][docs-grants] to permit other devices in the tailnet to use the peer relay.

## Step 1: Configure a device as a peer relay

To use the peer relay feature for faster relayed connections, you must configure at least one device in the tailnet to function as a peer relay. Only devices that meet the [peer relay requirements][ar-peer-relay-device-requirements] and that you explicitly designate can act as peer relays.

To set up a device as a peer relay:

1. On the device you want to configure as a peer relay, start the Tailscale client and authenticate it to your tailnet.
2. Open a terminal or command prompt on the device.
3. Use the [tailscale set][docs-tailscale-cli-set] command with the --relay-server-port option to specify the UDP port for peer relay traffic. For example, to configure the device to use UDP port 40000 for peer relay traffic, run the following command:

   ```shell
   tailscale set --relay-server-port=40000
   ```

> Tip:
>
> You can also use the --relay-server-static-endpoints flag with the tailscale set command to specify additional [static endpoints][ar-static-endpoints] to advertise to peer relay participants.
