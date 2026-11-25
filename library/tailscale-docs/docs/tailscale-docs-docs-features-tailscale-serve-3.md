---
title: "Tailscale Serve: Resources"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-serve.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Serve: Resources."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-serve.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-serve-2.md
---

# Tailscale Serve

> Source: https://tailscale.com/docs/features/tailscale-serve.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Serve: Resources.

## Resources

* Explore the collection of [Serve use case examples][docs-serve-examples] for inspiration and ideas.
* [Use the PROXY protocol][docs-tailscale-serve-proxy-protocol].
* [Use the TCP forwarder][docs-tailscale-serve-tcp-forwarder].
* [Reset the Serve configuration][docs-tailscale-serve-reset-serve].
* [Disable Serve][docs-tailscale-serve-disable-serve].

## Limitations

* DNS names are restricted to your tailnet's domain name (device-name.tailnet-name.ts.net).
* Because of macOS app sandbox limitations, serving files and directories is limited to the [open source variant of the Tailscale client for macOS][docs-macos-variants].
* Serving a file, directory, or Unix socket requires root. Forwarding a port does not require root.
  * On Linux and on the [open source variant][docs-macos-variants] of the Tailscale client for macOS, run the command with sudo.
  * On Windows, run the command from an Administrator console.
* The same port number cannot be used for Serve (available only within the tailnet) and Funnel (available within the tailnet and to the public) at the same time.
  * If the most recent command to configure the port was serve, then the port will be completely private.
  * If the most recent command to configure the port was funnel, then the port will be completely public.

## Troubleshooting

Tailscale Serve requires that you [enable HTTPS][docs-enabling-https] in your tailnet to automatically provision TLS certificates for your unique [tailnet DNS name][docs-tailnet-name]. If you use the interactive CLI flow as described in the [Get started with Serve][ar-get-started-with-serve] section, Tailscale automatically enables HTTPS if it is not already enabled.

[ar-get-started-with-serve]: #get-started-with-serve

[docs-access-control]: /docs/features/access-control

[docs-app-capabilities]: /docs/features/access-control/grants/grants-app-capabilities

[docs-cli]: /docs/reference/tailscale-cli

[docs-enabling-https]: /docs/how-to/set-up-https-certificates

[docs-funnel]: /docs/features/tailscale-funnel

[docs-macos-variants]: /docs/concepts/macos-variants

[docs-serve-examples]: /docs/reference/examples/serve

[docs-serve-examples-app-caps]: /docs/reference/examples/serve#forward-app-capabilities-to-a-local-service

[docs-tags]: /docs/features/tags

[docs-tailnet-name]: /docs/concepts/tailnet-name

[docs-tailscale-funnel]: /docs/reference/tailscale-cli/funnel

[docs-tailscale-identity]: /docs/concepts/tailscale-identity

[docs-tailscale-serve-disable-serve]: /docs/reference/tailscale-cli/serve#disable-tailscale-serve

[docs-tailscale-serve-proxy-protocol]: /docs/reference/tailscale-cli/serve#use-the-proxy-protocol

[docs-tailscale-serve-reset-serve]: /docs/reference/tailscale-cli/serve#reset-tailscale-serve

[docs-tailscale-serve-tcp-forwarder]: /docs/reference/tailscale-cli/serve#use-a-tcp-forwarder

[docs-tailscale-serve]: /docs/reference/tailscale-cli/serve

[xt-grafana-config-auth-proxy]: https://grafana.com/docs/grafana/latest/setup-grafana/configure-security/configure-authentication/auth-proxy/#configure-auth-proxy-authentication

[xt-rfc-2047]: https://www.rfc-editor.org/rfc/rfc2047.html
