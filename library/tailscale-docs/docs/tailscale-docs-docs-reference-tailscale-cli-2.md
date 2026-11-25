---
title: "Tailscale CLI: up"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscale-cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale CLI: up."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-3.md
---

# Tailscale CLI

> Source: https://tailscale.com/docs/reference/tailscale-cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale CLI: up.

## up

Connect your device to Tailscale and authenticate if needed.

```shell
tailscale up [flags]
```

Running tailscale up without any flags connects to Tailscale.

Common flags:

## up (cont. 1)

* --accept-routes Accept [subnet routes][docs-subnets] that other nodes advertise. The default depends on the host operating system. For certain platforms - Windows, iOS, Android, the macOS App Store variant, and the macOS standalone variant - the default is to accept routes. All other platforms default to not accepting routes.
* --advertise-exit-node Offer to be an [exit node][docs-exit-nodes] for outbound internet traffic from the Tailscale network. Defaults to not offering to be an exit node.
* --advertise-routes=<ip> Expose physical [subnet routes][docs-subnets] to your entire Tailscale network.
* --exit-node=<ip|name> Provide a [Tailscale IP][docs-ip-and-dns-addresses] or [machine name][docs-machine-names] to use as an exit node. To disable the use of an exit node, pass the flag with an empty argument: --exit-node=.
* --exit-node-allow-lan-access Allow the client node access to its own LAN while connected to an exit node. Defaults to not allowing access while connected to an exit node.
* --force-reauth Force re-authentication.
* --snat-subnet-routes (Linux only) Disable source NAT. In normal operations, a subnet device sees the traffic originating from the subnet router. This simplifies routing, but does not allow traversing multiple networks. By disabling source NAT, the end machine sees the LAN IP address of the originating machine as the source.
* --stateful-filtering Enable stateful filtering for [subnet routers][docs-subnets] and [exit nodes][docs-exit-nodes]. When enabled, inbound packets with another node's destination IP are dropped, unless they are a part of a tracked outbound connection from that node. Defaults to disabled.
* --shields-up [Block incoming connections][docs-client-preferences] from other devices on your Tailscale network. Useful for personal devices that only make outgoing connections.

## up (cont. 2)

* --ssh Run a [Tailscale SSH][docs-tailscale-ssh] server, permitting access per the tailnet administrator's declared [access policy][docs-acls], or the [default policy][docs-acl-samples-all-default] if none is defined. Defaults to false.

For a complete list of available flags, refer to the [tailscale up][docs-tailscale-up] topic.

## down

Disconnect from Tailscale. Running this command is the same as choosing to disconnect from or quit a Tailscale client.

```shell
tailscale down
```

When disconnected, you cannot reach devices over Tailscale. To reconnect, re-run tailscale up without any flags.

Available flags:

* --accept-risk=<risk> Accept risk and skip confirmation for risk type. This can be either lose-ssh or all, or an empty string to not accept risk.
* --reason="<description>" Specify the reason (inside quotes) for disconnecting Tailscale when the [system policies][docs-mdm-keys] AlwaysOn.Enabled and AlwaysOn.OverrideWithReason are enabled. For example, tailscale down --reason="DNS issues".
