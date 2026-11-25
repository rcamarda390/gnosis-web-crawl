---
title: "Tailscale CLI: web"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscale-cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale CLI: web."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-12.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-14.md
---

# Tailscale CLI

> Source: https://tailscale.com/docs/reference/tailscale-cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale CLI: web.

## web

Start a web server for controlling the tailscaled daemon. Starting a web server is useful when the CLI or a native app is impractical (such as on NAS devices).

```shell
tailscale web [flags]
```

Available flags:

* --cgi=<true|false> Run the web server as a CGI script. Defaults to false.
* --listen=<ip|name> Set the listen address. Use port 0 for automatic. Defaults to localhost:8088.
* --origin=<hostname> Origin at which the web UI is served (if behind a reverse proxy or used with CGI).
* --prefix=<string> Set the URL prefix added to requests (for CGI or reverse proxies).
* --readonly Run the web server in read-only mode.

## whoami

Get the machine and user identity of the current machine.

This is equivalent to running tailscale whois on one of the current machine's own Tailscale IP addresses.

```shell
tailscale whoami [--json]
```

Available flags:

* --json Output in JSON format.

## whois

Get the machine and user associated with a Tailscale IP.

```shell
tailscale whois ip[:port]
```

For user devices, this command returns:

```
Machine:
  Name:
  ID:
  Addresses:
  AllowedIPs:
User:
  Name:
  ID:
Capabilities:
```

For devices that are tagged, this command returns:

```
Machine:
  Name:
  ID:
  Addresses:
  AllowedIPs:
  Tags:
Capabilities:
```

For each of these fields:

* Machine, Name is the [machine name][docs-machine-names] of the device. If you use [MagicDNS][docs-magicdns], you can also use this name to connect.
* Machine, ID is the [node id][docs-terminology-and-concepts-node] of the device.
* Machine, Addresses are the [Tailscale IP][docs-100.x-addresses], which you can use to connect to the device.
* Machine, AllowedIPs are the subnet routes available to the device.
* Machine, Tags are the tags to which the device belongs.
* User, Name is the email address for the owner of the device.
* User, ID is the unique ID of the user
* Capabilities show the grants for the device.

Running tailscale whois with the --json flag will return a machine-readable JSON response. (Note that the --json option must come before the ip[:port] argument.)

```shell
tailscale whois --json ip[:port]
```

Available flags:

* --json Output in JSON format.
* --proto=<proto> Protocol for the WhoIs request; one of tcp or udp; empty means both.
