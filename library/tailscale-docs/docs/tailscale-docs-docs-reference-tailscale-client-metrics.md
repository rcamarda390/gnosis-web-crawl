---
title: "Tailscale client metrics"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscale-client-metrics.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale client metrics."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-client-metrics-2.md
---

# Tailscale client metrics

> Source: https://tailscale.com/docs/reference/tailscale-client-metrics.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale client metrics.

Last validated Jul 28, 2026

You can expose and collect Tailscale client metrics for use with monitoring systems such as [Prometheus][xt-prometheus] or [Grafana][docs-grafana] for your Tailscale network (known as a tailnet). These metrics provide insights into client behavior, health, and performance. For example, you can monitor information about client connectivity to [subnet routers][docs-tailscale-subnet-router] configured in your tailnet.

> Note:
>
> Tailscale client metrics are supported in Tailscale v1.78.0 and later.

## Available metrics

You can collect the following metrics from the Tailscale clients in your tailnet:

## Subnet router

Use the metrics in this section to collect Tailscale client information related to subnet routes.

tailscaled_advertised_routes

* The metric type is gauge.
* Displays the number of routes advertised by the client.
* Includes routes that are not approved.
* Does not include exit nodes.

tailscaled_approved_routes

* The metric type is gauge.
* Displays number of advertised routes that have been [approved][docs-subnet-route-approval] by an administrator.

## Peer relay servers

Use the metrics in this section to collect information about the local [peer relay][docs-peer-relays] instance.

tailscaled_peer_relay_forwarded_packets_total

* The metric type is counter.
* Displays the number of packets forwarded by the local peer relay instance.
* Labels:
  * transport_in: The transport protocol used for incoming packets. Possible values are udp4 for UDP over IPv4 and udp6 for UDP over IPv6.
  * transport_out: The transport protocol used for outgoing packets. Possible values are udp4 for UDP over IPv4 and udp6 for UDP over IPv6.

tailscaled_peer_relay_forwarded_bytes_total

* The metric type is counter.
* Displays number of bytes forwarded by the local peer relay instance.
* Labels:
  * transport_in: The transport protocol used for incoming packets. Possible values are udp4 for UDP over IPv4 and udp6 for UDP over IPv6.
  * transport_out: The transport protocol used for outgoing packets. Possible values are udp4 for UDP over IPv4 and udp6 for UDP over IPv6.

tailscaled_peer_relay_endpoints

* The metric type is gauge.
* Displays number of endpoints (tunnels) currently served by the local peer relay instance.
* Labels:
  * state: The endpoint state. Possible values are connecting when one or both peers are negotiating a connection, and open for endpoints able to forward traffic.

## Health

Use the metrics in this section to collect Tailscale client information related to health.

tailscaled_health_messages

* The metric type is gauge.
* Displays the number of health messages currently reported by the Tailscale client.
* This metric has a type label, reporting health message type. For example, warning.

You can collect details about the health messages by running [tailscale status][docs-cli-status].

## DERP

Use the metrics in this section to collect Tailscale client information related to [DERP relay servers][docs-derp-servers].

tailscaled_home_derp_region_id

* The metric type is gauge.
* Displays the [DERP region][docs-derp-servers] ID of this node's home relay server.

## Tailscale Services

Use the metrics in this section to collect per-Service throughput for connections handled by Tailscale Serve on a [Tailscale Service][docs-tailscale-services] host. These metrics are available in Tailscale v1.102.0 and later.

tailscaled_serve_inbound_bytes_total

* The metric type is counter.
* Displays the number of bytes received from peers on Serve connections for Tailscale Services.

tailscaled_serve_outbound_bytes_total

* The metric type is counter.
* Displays the number of bytes sent to peers on Serve connections for Tailscale Services.

Both metrics contain a service label with the full Tailscale Service name, including the svc: prefix. For example, svc:my-app. These metrics don't include traffic from device-based Serve, Funnel, or layer 3 (TUN-mode) Tailscale Services.
