---
title: "Tailscale Peer Relays: Disable Peer Relay"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/peer-relay.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Peer Relays: Disable Peer Relay."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-peer-relay.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-peer-relay-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-peer-relay-5.md
---

# Tailscale Peer Relays

> Source: https://tailscale.com/docs/features/peer-relay.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Peer Relays: Disable Peer Relay.

## Disable Peer Relay

To disable peer relay for a device use the [tailscale set][docs-tailscale-cli-set] command with the --relay-server-port flag set to an empty string:

```shell
tailscale set --relay-server-port=""
```

## Examples

Example scenarios in which you would use Tailscale Peer Relays include:

* Accessing devices in a specific geographic region using peer relays located in that region to reduce latency.
* Using peer relays to connect to devices behind strict NATs or firewalls where direct connections are not possible.
* Setting up dedicated peer relay devices to handle high-throughput traffic for specific applications or services.

The following peer relay policy examples illustrate what the grant policy looks like in different scenarios.

## Use tagged peer relay devices

The following example lets all devices with the tag tag:us-east-vpc use peer relay devices tagged with tag:us-east-relays as underlay network relays when communicating with other devices in the tailnet. That means that other devices in the tailnet can use a device tagged with tag:us-east-relays as an underlay network relay when communicating with devices tagged with tag:us-east-vpc.

```json
{
  "grants": [
    {
      "src": ["tag:us-east-vpc"], // Devices behind a restrictive NAT that need to be accessed through the peer relay
      "dst": ["tag:us-east-relays"], // The devices functioning as peer relays for the src devices
      "app": {
        "tailscale.com/cap/relay": []
      }
    }
  ]
}
```

For this to work, you must also [configure the peer relay devices][ar-step-1] using the tailscale set command and create a grant access control policy that permits overlay network access to devices with the tag:us-east-vpc tag.

For example, this grant policy lets all members of the tailnet access devices with the tag:us-east-vpc tag on TCP ports 80 and 443.

```json
{
  "grants": [
    {
      "src": ["autogroup:member"],
      "dst": ["tag:us-east-vpc"],
      "ip": ["tcp:80","tcp:443"]
    }
  ]
}
```

## Use self as peer relay

It's possible for devices to use themselves as a peer relay. The following example lets the device with the hostname us-west-1 use itself as a peer relay. You might use this configuration in a scenario where you need to block all incoming ports to a device except for the UDP port used for peer relay traffic.

```json
{
  "grants": [
    {
      "src": ["us-west-1"],
      "dst": ["us-west-1"],
      "app": {
        "tailscale.com/cap/relay": []
      }
    }
  ]
}
```

For this to work, you must also [configure the device as a peer relay][ar-step-1] using the tailscale set with the UDP port for peer relay traffic.

## Security and access control

Peer relays can only relay traffic for devices in the same tailnet. The grant rule that assigns the tailscale.com/cap/relay capability acts as the access control mechanism — a device without that grant can't allocate relay bindings on the peer relay. You don't need a separate network grant to the peer relay device itself.

The UDP port you configure for peer relay traffic must be open and accessible from other devices in the tailnet. For example, if you configure a peer relay to use UDP port 40000, ensure that any firewalls or network security settings allow incoming traffic on that port.
