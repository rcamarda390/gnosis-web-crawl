---
title: "Tailscale client metrics: Throughput"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscale-client-metrics.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale client metrics: Throughput."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-client-metrics.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-client-metrics-3.md
---

# Tailscale client metrics

> Source: https://tailscale.com/docs/reference/tailscale-client-metrics.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale client metrics: Throughput.

## Throughput

Use the metrics in this section to collect Tailscale client information related to throughput.

tailscaled_inbound_packets_total

* The metric type is counter.
* Displays the number of packets received by the node from other peers.

tailscaled_inbound_bytes_total

* The metric type is counter.
* Displays the number of bytes received by the node from other peers.

tailscaled_outbound_packets_total

* The metric type is counter.
* Displays the number of packets sent by the device to other peers.

tailscaled_outbound_bytes_total

* The metric type is counter.
* Displays the number of bytes sent by the node to other peers.

All throughput metrics contain a path label, indicating [the type of connection][docs-connection-types] that
a packet took. The path label can contain one of the following values:

* direct_ipv4: Packets sent or received directly over IPv4.
* direct_ipv6: Packets sent or received directly over IPv6.
* derp: Packets sent or received through a [DERP relay][docs-derp-servers].
* peer_relay_ipv4: Packets sent or received through a [Tailscale Peer Relay][docs-peer-relays] over IPv4.
* peer_relay_ipv6: Packets sent or received through a [Tailscale Peer Relay][docs-peer-relays] over IPv6.

## Dropped packets

Use the metrics in this section to collect Tailscale client information related to dropped packets.

tailscaled_inbound_dropped_packets_total

* The metric type is counter.
* Displays the number of packets dropped after being received from other peers.

tailscaled_outbound_dropped_packets_total

* The metric type is counter.
* Displays the number of packets dropped while being sent to other peers.

Both the tailscaled_inbound_dropped_packets_total and tailscaled_outbound_dropped_packets_total metrics contain a reason label with one of the following values:

* acl: The reported packets dropped by [Tailscale access control][docs-access-control].
* multicast: The reported packets dropped because they were multicast.
* link_local_unicast: The reported packets dropped because they were link-local unicast.
* too_short: The reported packets dropped because they were too short.
* fragment: The reported packets dropped because they were IP fragments.
* unknown_protocol: The reported packets dropped because they had an unknown protocol.
* error: The reported packets dropped because of an error.

## Collect metrics

You can collect Tailscale metrics either from the Tailscale [web interface][docs-device-web-interface] or the [Tailscale CLI][docs-cli-metrics].

## Web interface

The Tailscale [web interface][docs-device-web-interface] exposes client metrics on the conventional /metrics path.

#### Access metrics locally

Each client exposes metrics locally through the [http://100.100.100.100/metrics][docs-what-is-quad100] URL. You can use this URL when the monitoring server (or agent) is running on the same host as the Tailscale client.

#### Collect metrics over Tailscale

To collect metrics over your tailnet, you must:

* Enable the Tailscale [web interface][docs-device-web-interface] on each device that you plan to expose metrics by running using the [tailscale set --webclient][docs-cli-set] command.
* Grant your monitoring server access to port 5252 of each device in your [tailnet policy file][docs-tailnet-policy-file].

We recommend using this method when your monitoring server is running on another device in your tailnet.

#### Expose metrics to other networks

You can make the web interface available through another network interface on your machine by running the [tailscale web][docs-cli-web] command. For example, if you have a local interface with an IP address 203.0.113.5, running tailscale web --readonly --listen 203.0.113.5:8080  makes metrics accessible at http://203.0.113.5:8080/metrics.

> Note:
>
> The tailscale web --readonly command starts a separate server that listens only on the provided IP address and port number. It does not expose metrics over a Tailscale IP address.
