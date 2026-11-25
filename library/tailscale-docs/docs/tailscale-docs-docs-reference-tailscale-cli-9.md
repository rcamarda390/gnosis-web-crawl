---
title: "Tailscale CLI: set"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscale-cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale CLI: set."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-8.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-10.md
---

# Tailscale CLI

> Source: https://tailscale.com/docs/reference/tailscale-cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale CLI: set.

## set

Change specified preferences.

Unlike [tailscale up][ar-up], this command does not require the complete set of desired settings. It only updates the settings you explicitly set. There are no default values. Note that when using [Fast User Switching][docs-fast-user-switching], changes made are only for the currently connected tailnet.

To show the current preference values, use the [get][ar-get] command.

```shell
tailscale set [flags]
```

Available flags:

## set (cont. 1)

* --accept-dns Accept [DNS configuration][docs-dns] from the admin console.
* --accept-risk=<risk> Accept risk and skip confirmation for risk type. This can be either lose-ssh or all, or an empty string to not accept risk.
* --accept-routes, --accept-routes=false Accept [subnet routes][docs-subnets] that other nodes advertise. The default depends on the host operating system. For certain platforms - Windows, iOS, Android, the macOS App Store variant, and the macOS standalone variant - the default is to accept routes. All other platforms default to not accepting routes.
* --advertise-connector Offer to be an [app connector][docs-app-connector] for domain-specific internet traffic for the tailnet.
* --advertise-exit-node, --advertise-exit-node=false Offer to be an exit node for internet traffic for the tailnet.
* --advertise-routes=<ip> Expose physical [subnet routes][docs-subnets] to your entire Tailscale network. This is a comma-separated string, such as "10.0.0.0/8,192.168.0.0/24", or an empty string to not advertise routes.
* --auto-update, --auto-update=false Enable or disable [auto-updates][docs-update-auto-updates] for the client.
* --exit-node=<ip|name> Provide a [Tailscale IP][docs-ip-and-dns-addresses] or [machine name][docs-machine-names] to use as an exit node. You can also use --exit-node=auto:any to track the suggested exit node and automatically switch to it when available exit nodes or network conditions change. To disable the use of an exit node, pass the flag with an empty argument using --exit-node=.
* --exit-node-allow-lan-access, --exit-node-allow-lan-access=false Allow the client node access to its own LAN while connected to an exit node.
* --hostname=<name>   Hostname to use for the device instead of the one provided by the OS. Note that this will change the machine name used in [MagicDNS][docs-magicdns].

## set (cont. 2)

* --netfilter-mode=<mode> Netfilter mode (one of on, nodivert, off). Refer to [Tailscale netfilter modes][docs-netfilter-modes] for more information.
* --nickname=<name>   [Nickname][docs-fast-user-switching-set-nickname] for the current account.
* --operator=<user>   A Unix username other than root to operate tailscaled. The operator can manage Serve and Funnel port targets, but serving a file, directory, or Unix socket still requires root.
* --relay-server-port=<port> Specify a UDP port to accept peer relay connections on. UDP port number (0 will pick a random unused port) for the relay server to bind to, on all interfaces, or empty string to disable relay server functionality. Refer to [Tailscale Peer Relays][docs-peer-relays] for more information.
* --relay-server-static-endpoints Use static endpoints for [Tailscale Peer Relays][docs-peer-relays].
* --report-posture Allow management plane to gather [device posture][docs-device-posture] information.
* --shields-up, --shields-up=false [Block incoming connections][docs-client-preferences] from other devices on your Tailscale network.
  Useful for personal devices that only make outgoing connections.
* --snat-subnet-routes Source NAT traffic to local routes advertised with --advertise-routes.
* --ssh, --ssh=false Run a [Tailscale SSH][docs-tailscale-ssh] server, permitting access per the tailnet administrator's declared [access policy][docs-acls], or the [default policy][docs-acl-samples-all-default] if none is defined.
* --stateful-filtering Apply stateful filtering to forwarded packets (subnet routers, exit nodes, and so on).
* --update-check Notify about available Tailscale updates.
* --webclient, --webclient=false Expose the [web interface][docs-device-web-interface] to your tailnet persistently in the background on port :5252.
