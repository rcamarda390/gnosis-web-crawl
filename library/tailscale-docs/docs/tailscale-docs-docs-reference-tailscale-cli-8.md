---
title: "Tailscale CLI: ping"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscale-cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale CLI: ping."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-7.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-9.md
---

# Tailscale CLI

> Source: https://tailscale.com/docs/reference/tailscale-cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale CLI: ping.

## ping

Attempt to ping another device exclusively over Tailscale.

The regular ping command often works fine over Tailscale, but tailscale ping provides more details about the connection over Tailscale that can be helpful when troubleshooting connectivity.

```shell
tailscale ping <hostname-or-ip>
```

You can call tailscale ping using either a [100.x.y.z address][docs-ip-and-dns-addresses] or a [machine name][docs-machine-names].

Available flags:

* --c Maximum number of pings to send. Defaults to 10.
* --icmp, --icmp=false Perform an ICMP-level ping (through WireGuard, but not the local host OS stack). Defaults to false.
* --peerapi, --peerapi=false Try hitting the peer's PeerAPI HTTP server. Defaults to false.
* --size=<size> Size of the ping message (default pings only). 0 for minimum size.
* --tsmp, --tsmp=false Perform a TSMP-level ping (through WireGuard, but not either host's OS stack). Defaults to false.
* --timeout=<duration> Maximum amount of time to wait before giving up on a ping. duration can be any value parseable by [time.ParseDuration()][xt-go-time-parseduration]. Defaults to 5s.
* --until-direct, --until-direct=false Stop once a direct path is established. Defaults to true.
* --verbose, --verbose=false Show verbose output. Defaults to false.

> Tip:
>
> There are [four types of ping messages][docs-ping-types] supported by the tailscale ping command.

## serve

Serve content and local servers from your Tailscale node to your tailnet.

To publicly share the local service to the internet, use the [funnel][ar-funnel] command.

```shell
tailscale serve <target>
tailscale serve <subcommand> [flags] <args>
```

Serving a file, a directory, or a Unix socket requires root. Forwarding a port does not. For details, refer to the [tailscale serve][docs-tailscale-serve] topic.

Subcommands:

* [status][docs-tailscale-serve-get-the-status] Gets the status.
* [reset][docs-tailscale-serve-reset-tailscale-serve] Resets the configuration.

For more information, refer to the [tailscale serve][docs-tailscale-serve] topic.

## service

Interact with [Tailscale Services][docs-tailscale-services] from this node's perspective as a client.

A Tailscale Service is a virtual service with its own IP addresses. This command lists only the services that this node can access according to your tailnet's [access policy][docs-acls].

```shell
tailscale service <subcommand>
```

Available subcommands:

* list Lists the Tailscale Services this node can access.

The list subcommand prints a table with the following columns:

* IP The Tailscale Service's Tailscale IP address.
* HOSTNAME The Tailscale Service's [MagicDNS][docs-magicdns] hostname.
* DISPLAY NAME The human-readable name of the Tailscale Service, if set.
* ENDPOINTS The ports the service listens on.
* TYPE The service's action types, such as http or ssh. If a service has no explicit action types, they are inferred from well-known ports.

The list subcommand outputs a table similar to the following:

```shell
 IP                 HOSTNAME                           DISPLAY NAME     ENDPOINTS     TYPE
 100.97.38.19       my-k8s.<tailnet>.ts.net            -                tcp:80        kubernetes
 100.113.249.89     my-mysql.<tailnet>.ts.net          -                tcp:3306      mysql
 100.66.16.169      my-http.<tailnet>.ts.net           -                tcp:80        http
 100.121.49.147     my-postgresql.<tailnet>.ts.net     -                tcp:5432      postgresql
 100.70.193.69      my-rdp.<tailnet>.ts.net            -                tcp:3389      rdp
 100.97.223.101     my-ssh.<tailnet>.ts.net            -                tcp:22        ssh
 100.94.19.52       my-tcp.<tailnet>.ts.net            -                tcp:9000      tcp
 100.94.254.78      my-vnc.<tailnet>.ts.net            -                tcp:5900      vnc
```

Available flags for list:

* --json Output the list of Services in JSON format.
