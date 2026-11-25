---
title: "tailscaled daemon: Flags to tailscaled"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscaled.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use tailscaled daemon: Flags to tailscaled."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscaled.md
---

# tailscaled daemon

> Source: https://tailscale.com/docs/reference/tailscaled.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use tailscaled daemon: Flags to tailscaled.

## Flags to tailscaled

tailscaled has numerous flags (command-line arguments) that do
various things. Some are not stable interfaces and meant primarily for
debugging. Some of the more frequently used and stable ones are:

* --tun=NAME to specify the TUN device name, or userspace-networking as a magic value to not use kernel support and do everything in-process.
* --port=N to set the UDP port to listen on for peer-to-peer traffic; 0 means to auto-select.
* --verbose=N, where N defaults to 0. Values 1 or higher are increasingly verbose.
* --debug=localhost:8080, to run a debug HTTP server serving paths such as /debug/pprof, /debug/metrics, /debug/ipn, or /debug/magicsock. The exact details of what's accessible over the debug server is subject to change over time.
* --no-logs-no-support disables telemetry and opts you out of getting any support that would then require such telemetry for debugging

To control where and how state (including preferences and keys) is stored, use:

* --statedir= for a directory on disk where to store configuration files, keys,
  Taildrop files, and other state.

* --state= to either a /path/to/file, kube:<secret-name> to use
  Kubernetes secrets, arn:aws:ssm:... to store state in AWS Systems Manager (SSM), or  mem: to not store state and register as an ephemeral node. By default, if not provided, the state is stored in <statedir>/tailscaled.state.

  When using AWS SSM, you can optionally append ?kmsKey=<key> to encrypt the state using an AWS Key Management Service (KMS) key. The KMS key can be a key ID, alias, or full Amazon Resource Name (ARN). If you don't specify a KMS key, the state stored in AWS SSM is not encrypted.

* --encrypt-state to optionally encrypt the state file using the local TPM
  device on Linux.

There are also two flags to run proxies:

## Flags to tailscaled (cont. 1)

* --socks5-server=[host]:port, to run a SOCK5 server, making your tailnet accessible by using SOCKS5
* --outbound-http-proxy-listen=[host]:port, to run an HTTP proxy server, making your tailnet accessible by using HTTP.

The SOCK5 and HTTP proxy may have the same value in which case only
one port is opened but will automatically vary which protocol it
speaks based on what the client says first.

To apply [system policies][docs-system-policies]:

* --syspolicy-file path to a JSON syspolicy file applied as a device-scope policy source; empty disables

The following flags take an action and exit:

* --version prints version info and exits
* --cleanup cleans up system state from a previous run

## Setting flags

Setting tailscaled flags varies by platform.

On Linux, you can modify the FLAGS in /etc/default/tailscaled,
which the systemd unit definition will include.

On NixOS, /etc/default/tailscaled is managed as part of the declarative
configuration. Set flags through your NixOS configuration rather than editing
the file directly.

## Environment variables

### Windows

You can set some environment variables on Windows by doing the following:

* Create a tailscaled-env.txt file in C:\ProgramData\Tailscale.
* In the tailscaled-env.txt file you can set PORT=N (for example, to change the default UDP listen port).
* Save the file and run net stop Tailscale, net start Tailscale to apply the changes.

[docs-cli]: /docs/reference/tailscale-cli

[docs-macos-variants]: /docs/concepts/macos-variants

[docs-system-policies]: /docs/features/tailscale-system-policies
