---
title: "Connect devices outside your tailnet: Limitations"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/connect-outside-tailnet.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect devices outside your tailnet: Limitations."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-connect-outside-tailnet.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-connect-outside-tailnet-2.md
---

# Connect devices outside your tailnet

> Source: https://tailscale.com/docs/aperture/connect-outside-tailnet.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect devices outside your tailnet: Limitations.

## Limitations

The following limitations apply to these connection methods:

* The Aperture CLI bridge proxy listens on a random local port and configures the agents the Aperture CLI launches. Use ts-unplug when you need a fixed port for other tools.
* ts-unplug must be built from source. Pre-built binaries are not available.
* ts-unplug listens on localhost only. Other devices on the same network cannot access the proxy.
* Each bridge or ts-unplug instance creates a separate tailnet node. If you need many instances, consider using [auth keys][docs-auth-keys] with appropriate tags and access control policies.

[ar-connect-bridge]: #connect-using-an-aperture-cli-bridge

[ar-connect-ts-unplug]: #connect-using-ts-unplug

[docs-aperture-cli-bridge-delete]: /docs/aperture/cli#delete-a-bridge

[docs-aperture-cli-bridges]: /docs/aperture/cli#bridges

[docs-aperture-cli-install]: /docs/aperture/cli#install-the-aperture-cli

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-tailnet]: /docs/concepts/tailnet

[docs-use-your-tools]: /docs/aperture/use-your-tools

[xt-gh-ts-plug]: https://github.com/tailscale/ts-plug

[xt-go-install]: https://go.dev/doc/install
