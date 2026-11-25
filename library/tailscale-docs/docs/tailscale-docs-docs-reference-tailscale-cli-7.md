---
title: "Tailscale CLI: login (cont. 3)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscale-cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale CLI: login (cont. 3)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-6.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-8.md
---

# Tailscale CLI

> Source: https://tailscale.com/docs/reference/tailscale-cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale CLI: login (cont. 3).

## login (cont. 3)

* --shields-up [Block incoming connections][docs-client-preferences] from other devices on your Tailscale network. Useful for personal devices that only make outgoing connections.
* --snat-subnet-routes Source NAT traffic to local routes advertised with --advertise-routes.
* --ssh Run a [Tailscale SSH][docs-tailscale-ssh] server, permitting access per the tailnet administrator's declared [access policy][docs-acls], or the [default policy][docs-acl-samples-all-default] if none is defined. Defaults to false.
* --timeout=<duration> Maximum amount of time to wait for the Tailscale service to initialize. duration can be any value parseable by [time.ParseDuration()][xt-go-time-parseduration]. Defaults to 0s, which blocks forever.
* --unattended(Windows only) Run in [unattended mode][docs-run-unattended] where Tailscale keeps running even after the current user logs out.

## logout

Disconnect from Tailscale and expire the current log in. The next time you run tailscale up, you'll need to reauthenticate your device.

```shell
tailscale logout
```

If you run tailscale logout on an [ephemeral node][docs-ephemeral-nodes], the node will be removed from your tailnet immediately.

Available flags:

* --reason Reason for the logout, if required by a [system policy][docs-mdm-keys].

## metrics

Expose and collect [Tailscale client metrics][docs-client-metrics] for use with third-party monitoring systems.

```shell
tailscale metrics
```

Subcommands:

* print Shows client metrics in the current terminal session.
* write Writes metric values to a text file.

## netcheck

Get a report on your current physical network conditions. This command is provided to help debug connection troubles.

```shell
tailscale netcheck
```

netcheck will output a report like this:

```shell
Report:
	* Time: 2025-03-13T16:35:03.336481Z
	* UDP: true
	* IPv4: yes, <ipv4-address>
	* IPv6: yes, <ipv6-address>
	* MappingVariesByDestIP: false
	* PortMapping:
	* Nearest DERP: Seattle
	* DERP latency:
		- sea: 24.2ms  (Seattle)
		- sfo: 50.5ms  (San Francisco)
		- lax: 57.2ms  (Los Angeles)
		- den: 58.5ms  (Denver)
		- dfw: 63ms    (Dallas)
		- ord: 73.3ms  (Chicago)
```

(In the example output, the list of [DERP servers][docs-derp-servers] is truncated for brevity.)

* UDP shows whether UDP traffic is enabled on the current network. If this is false, it's unlikely Tailscale will be able to make point-to-point connections, and will instead rely on our [encrypted TCP relays (DERP)][docs-derp-servers]
* IPv4 and IPv6 show your network public IP addresses and support for both protocols.
* MappingVariesByDestIP describes whether your device is behind a difficult NAT that varies the device's IP address depending on the destination.
* HairPinning describes whether your router can route connections from endpoints on your LAN back to your LAN using those endpoints' globally-mapped IPv4 addresses/ports.
* PortMapping describes a list of which three port-mapping services exist on your router. Possible values are "UPnP", "NAT-PMP", and "PCP".
* DERP latency and Nearest DERP describe latency from our [encrypted TCP relays (DERP)][docs-derp-servers]. The lowest latency ("nearest") server is used for traffic.

If any fields are blank, it means Tailscale wasn't able to measure that network property.

All the information from tailscale netcheck is also available in the [Machines](https://console.tailscale.com/admin/machines) page of the admin console, by selecting a particular machine.

Available flags:

## netcheck (cont. 1)

* --every=<duration> If non-zero, do an incremental report with the given frequency.
* --format=<format> Output format; empty (for human-readable), json or json-line.
* --verbose Verbose logs.
* --bind-address Send and receive connectivity probes using this locally bound IP address.
* --bind-port Send and receive connectivity probes using this UDP port.

## nc

Connect to a port on a host, connected to stdin/stdout.

```shell
tailscale nc <hostname-or-IP> <port>
```
