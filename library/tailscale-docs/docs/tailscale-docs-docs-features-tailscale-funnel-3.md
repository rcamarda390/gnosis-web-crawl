---
title: "Tailscale Funnel: Create a Funnel"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-funnel.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Funnel: Create a Funnel."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-funnel.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-funnel-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-funnel-4.md
---

# Tailscale Funnel

> Source: https://tailscale.com/docs/features/tailscale-funnel.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Funnel: Create a Funnel.

## Create a Funnel

To create a Funnel, use the tailscale funnel command and pass the target you want to share. You can share a service, a file, or a directory. You can also optionally pass any of the [available flags][docs-tailscale-funnel-flags].

```shell
tailscale funnel 3000
Available on the internet:
https://amelie-workstation.pango-lin.ts.net

|-- / proxy http://127.0.0.1:3000

Press Ctrl+C to exit.
```

When you use Tailscale Funnel, the Funnel relay servers show up in your device's list of Tailscale peers. All peers using the command [tailscale status --json][docs-cli-status] display.

> Warning:
>
> Sharing files and directories with Funnel only works with the [open source variants][docs-macos-variants] of the Tailscale client for macOS. Other variants have sandbox limitations.
>
> You can only use Funnel to share ports if you installed Tailscale for macOS from the App Store or as a Standalone variant system extension.

## Resources

* Explore the collection of [Funnel use case examples][docs-funnel-examples] for inspiration and ideas.
* [Use the PROXY protocol][docs-tailscale-funnel-proxy-protocol].
* [Use the TCP forwarder][docs-tailscale-funnel-tcp-forwarder].
* [Reset the Funnel configuration][docs-tailscale-funnel-reset-funnel].
* [Disable Funnel][docs-tailscale-funnel-disable-funnel].

## Troubleshooting

Trouble with Funnels is usually related to one of the following issues:

* [Funnel node attribute][ar-funnel-node-attribute]
* [HTTPS certificates][ar-https]
* [Access controls][ar-access-controls]
* [DNS propagation][ar-dns]

## Funnel node attribute

Tailscale Funnel requires a [node attribute][docs-node-attribute] (nodeAttrs) of funnel in your tailnet policy file to tell Tailscale who can use Funnel. If you use the Tailscale CLI to enable Funnel, Tailscale ensures this requirement is met. Alternatively, you can manually add the node attribute for Funnel. You need to be an [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) of a tailnet to modify a tailnet policy file.

1. Open the [Access controls](https://console.tailscale.com/admin/acls) page of the admin console.
2. Expand the Funnel section and select Add Funnel to policy.

This adds the default nodeAttrs section and saves the tailnet policy file automatically.

```json
"nodeAttrs": [
  {
    "target": ["autogroup:member"],
    "attr":   ["funnel"],
  },
],
```

\[Missing snippet: visual\_policy\_editor.mdx]

## HTTPS certificates

Tailscale Funnel requires valid [HTTPS certificates][docs-enabling-https] for your tailnet to automatically provision TLS certificates for your unique tailnet DNS name. If you use the Tailscale CLI to enable Funnel, Tailscale ensures this requirement is met.

## Access controls

If the funnel node attribute in your tailnet policy file doesn't permit you to use Funnel, you won't be able to. The default node attribute to enable Funnel includes all tailnet members by default, but [Owners, Admins, and Network admins](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) can modify this to further restrict access.
