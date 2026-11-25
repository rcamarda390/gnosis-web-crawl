---
title: "Tailscale CLI: appc-routes"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscale-cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale CLI: appc-routes."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-13.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-15.md
---

# Tailscale CLI

> Source: https://tailscale.com/docs/reference/tailscale-cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale CLI: appc-routes.

## appc-routes

Print the current [app connector][docs-app-connector] route status.

By default this command prints the domains configured in the app connector
configuration and how many routes have been learned for each domain.

```shell
tailscale appc-routes [flags]
```

Available flags:

* --all Print learned domains and routes and extra policy configured routes.
* --map Print the map of learned domains.
* --n Print the total number of routes this node advertises.

[ar-completion]: #completion

[ar-funnel]: #funnel

[ar-get]: #get

[ar-serve]: #serve

[ar-set]: #set

[ar-up]: #up

[ar-version]: #version

[bl-opensource-coordination-server]: /blog/opensource#the-open-source-coordination-server

[docs-100.x-addresses]: /docs/concepts/tailscale-ip-addresses

[docs-acl-samples-all-default]: /docs/reference/examples/acls#allow-all-default-acl

[docs-acls]: /docs/features/access-control/acls

[docs-app-connector]: /docs/features/app-connectors

[docs-apple-sysext]: /docs/concepts/macos-sysext

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-auto-exit-nodes]: /docs/features/exit-nodes/auto-exit-nodes

[docs-client-metrics]: /docs/reference/tailscale-client-metrics

[docs-client-preferences]: /docs/features/client/manage-preferences

[docs-derp-servers]: /docs/reference/derp-servers

[docs-device-posture]: /docs/features/device-posture

[docs-device-web-interface]: /docs/features/client/device-web-interface

[docs-dns]: /docs/reference/dns-in-tailscale

[docs-enabling-https]: /docs/how-to/set-up-https-certificates

[docs-ephemeral-nodes]: /docs/features/ephemeral-nodes

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-fast-user-switching]: /docs/features/client/fast-user-switching

[docs-fast-user-switching-set-nickname]: /docs/features/client/fast-user-switching#setting-a-nickname

[docs-ip-and-dns-addresses]: /docs/concepts/ip-and-dns-addresses

[docs-kernel-vs-userspace-routers-kernel]: /docs/reference/kernel-vs-userspace-routers#kernel-mode

## appc-routes (cont. 1)

[docs-kernel-vs-userspace-routers-netstack]: /docs/reference/kernel-vs-userspace-routers#userspace-netstack-mode

[docs-linux-systray]: /docs/features/client/linux-systray

[docs-machine-names]: /docs/concepts/machine-names

[docs-macos-mac-app-store]: /docs/concepts/macos-variants#mac-app-store-variant

[docs-macos-standalone]: /docs/concepts/macos-variants#standalone-variant

[docs-magicdns]: /docs/features/magicdns

[docs-mdm-keys]: /docs/features/tailscale-system-policies

[docs-netfilter-modes]: /docs/reference/netfilter-modes

[docs-oauth-clients]: /docs/features/oauth-clients

[docs-peer-relays]: /docs/features/peer-relay

[docs-ping-types]: /docs/reference/ping-types

[docs-policy-syntax-tag-owners]: /docs/reference/syntax/policy-file#tag-owners

[docs-release-stages-beta]: /docs/reference/tailscale-release-stages#beta

[docs-release-tracks]: /docs/reference/tailscale-client-versions#client-release-tracks

[docs-run-unattended]: /docs/how-to/run-unattended

[docs-secure-auth-key-cli]: /docs/features/access-control/auth-keys/how-to/secure-auth-keys

[docs-subnets]: /docs/features/subnet-routers

[docs-taildrive]: /docs/features/taildrive

[docs-taildrop]: /docs/features/taildrop

[docs-tailnet-lock]: /docs/features/tailnet-lock

[docs-tailscale-funnel]: /docs/reference/tailscale-cli/funnel

[docs-tailscale-funnel-get-the-status]: /docs/reference/tailscale-cli/funnel#get-the-status

[docs-tailscale-funnel-reset-tailscale-funnel]: /docs/reference/tailscale-cli/funnel#reset-tailscale-funnel

[docs-tailscale-lock]: /docs/reference/tailscale-cli/lock

[docs-tailscale-lock-lock-add]: /docs/reference/tailscale-cli/lock#lock-add

[docs-tailscale-lock-lock-init]: /docs/reference/tailscale-cli/lock#lock-init

[docs-tailscale-lock-lock-remove]: /docs/reference/tailscale-cli/lock#lock-remove

[docs-tailscale-lock-lock-sign]: /docs/reference/tailscale-cli/lock#lock-sign

[docs-tailscale-lock-lock-status]: /docs/reference/tailscale-cli/lock#lock-status
